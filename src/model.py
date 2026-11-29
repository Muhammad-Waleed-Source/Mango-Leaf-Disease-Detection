"""Model loading, preprocessing, batched inference, and Grad-CAM explainability."""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import matplotlib
import numpy as np
import timm
import torch
import torch.nn.functional as F
from PIL import Image, ImageOps
from timm.data import create_transform, resolve_model_data_config

from src.config import ModelConfig, load_model_config, resolve_weights_path


@dataclass(frozen=True)
class PredictionResult:
    """Structured inference result for a single mango leaf image."""

    predicted_class: str
    confidence: float
    probabilities: dict[str, float]
    latency_ms: float
    image_size: tuple[int, int]
    gradcam_image: Image.Image | None = None


def _get_model_crop_preview(
    image: Image.Image,
    resize_short: int = 256,
    crop_size: int = 224,
    display_size: int = 336,
) -> Image.Image:
    """Create a crisp square preview matching timm Resize(256) + CenterCrop(224)."""
    orig_w, orig_h = image.size
    if orig_w <= orig_h:
        new_w = resize_short
        new_h = max(resize_short, int(round(orig_h * resize_short / max(orig_w, 1))))
    else:
        new_h = resize_short
        new_w = max(resize_short, int(round(orig_w * resize_short / max(orig_h, 1))))

    resized = image.resize((new_w, new_h), resample=Image.Resampling.BICUBIC)
    left = (new_w - crop_size) // 2
    top = (new_h - crop_size) // 2
    cropped = resized.crop((left, top, left + crop_size, top + crop_size))
    return cropped.resize((display_size, display_size), resample=Image.Resampling.BICUBIC)


def _overlay_layercam(image: Image.Image, cam_grid: np.ndarray, display_size: int = 336) -> Image.Image:
    """Blend a 2D normalized LayerCAM map onto the model-inspected leaf crop."""
    base_crop = _get_model_crop_preview(image, display_size=display_size)
    cam_sharp = np.power(np.clip(cam_grid, 0.0, 1.0), 1.35)
    cam_uint8 = np.clip(cam_sharp * 255.0, 0, 255).astype(np.uint8)
    cam_patch = Image.fromarray(cam_uint8, mode="L").resize(
        (display_size, display_size),
        resample=Image.Resampling.BICUBIC,
    )

    cam_arr = np.asarray(cam_patch, dtype=np.float32) / 255.0
    heat_rgba = matplotlib.colormaps["turbo"](cam_arr)
    heat_rgb = (heat_rgba[:, :, :3] * 255.0).astype(np.float32)

    alpha = np.clip((cam_arr - 0.16) / 0.84, 0.0, 1.0)[:, :, np.newaxis] * 0.62
    base_rgb = np.asarray(base_crop, dtype=np.float32)
    blended = base_rgb * (1.0 - alpha) + heat_rgb * alpha
    return Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8), mode="RGB")


class MangoDiseaseClassifier:
    """ConvNeXtV2-Tiny transfer-learning inference engine for mango leaf classification."""

    def __init__(
        self,
        config_path: Path | None = None,
        weights_path: Path | None = None,
        device: str | None = None,
    ) -> None:
        self.config: ModelConfig = load_model_config(config_path)
        self.weights_path: Path = resolve_weights_path(weights_path)
        self._gradcam_lock = threading.Lock()
        if device is not None:
            self.device = torch.device(device)
        else:
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        self.model = timm.create_model(
            self.config.model_id,
            pretrained=False,
            num_classes=self.config.num_classes,
        )
        state_dict = torch.load(self.weights_path, map_location="cpu", weights_only=True)
        self.model.load_state_dict(state_dict)
        self.model.to(self.device)
        self.model.eval()

        data_config = resolve_model_data_config(self.model)
        self.transform = create_transform(**data_config, is_training=False)

    @property
    def device_label(self) -> str:
        """Human-readable compute device badge string."""
        if self.device.type == "cuda":
            name = torch.cuda.get_device_name(0)
            return f"CUDA ({name})"
        return "CPU"

    def _prepare_rgb(self, image: Image.Image) -> Image.Image:
        """Apply EXIF orientation correction and normalize to RGB."""
        return ImageOps.exif_transpose(image).convert("RGB")

    def _compute_layercam_map(self, input_tensor: torch.Tensor, target_idx: int) -> np.ndarray:
        """Compute 14x14 stage-2 LayerCAM saliency map for sharper lesion localization."""
        target_stage = self.model.stages[2]
        captured: dict[str, torch.Tensor] = {}

        def _capture_hook(_module: torch.nn.Module, _inp: tuple[torch.Tensor, ...], output: torch.Tensor) -> None:
            captured["act"] = output
            output.retain_grad()

        with self._gradcam_lock:
            handle = target_stage.register_forward_hook(_capture_hook)
            try:
                with torch.enable_grad():
                    x_req = input_tensor.detach().clone().requires_grad_(True)
                    logits = self.model(x_req)
                    self.model.zero_grad(set_to_none=True)
                    logits[0, target_idx].backward()
                    acts = captured["act"].detach()[0]
                    grads = captured["act"].grad.detach()[0]
            finally:
                handle.remove()
                self.model.zero_grad(set_to_none=True)

        cam = F.relu((F.relu(grads) * acts).sum(dim=0))
        cam_np = cam.cpu().numpy()
        cam_min = float(cam_np.min())
        cam_shifted = cam_np - cam_min
        max_val = float(cam_shifted.max())
        if max_val > 1e-8:
            cam_norm = cam_shifted / max_val
        else:
            cam_norm = np.zeros_like(cam_shifted, dtype=np.float32)
        return cam_norm.astype(np.float32)

    def predict(self, image: Image.Image, include_gradcam: bool = True) -> PredictionResult:
        """Predict disease class, full probability distribution, and optional Grad-CAM overlay."""
        rgb_image = self._prepare_rgb(image)
        input_tensor = self.transform(rgb_image).unsqueeze(0).to(self.device)

        t0 = time.perf_counter()
        with torch.inference_mode():
            logits = self.model(input_tensor)
            probs_tensor = torch.softmax(logits, dim=1)[0].cpu()

        probs_list = probs_tensor.tolist()
        ranked_pairs = sorted(
            zip(self.config.class_names, probs_list),
            key=lambda item: item[1],
            reverse=True,
        )
        probabilities = {label: float(prob) for label, prob in ranked_pairs}
        top_idx = int(torch.argmax(probs_tensor).item())
        top_class = self.config.class_names[top_idx]
        top_conf = float(probs_list[top_idx])

        gradcam_img: Image.Image | None = None
        if include_gradcam:
            cam_map = self._compute_layercam_map(input_tensor, top_idx)
            gradcam_img = _overlay_layercam(rgb_image, cam_map)

        latency_ms = (time.perf_counter() - t0) * 1000.0
        return PredictionResult(
            predicted_class=top_class,
            confidence=top_conf,
            probabilities=probabilities,
            latency_ms=latency_ms,
            image_size=rgb_image.size,
            gradcam_image=gradcam_img,
        )

    def predict_batch(
        self,
        named_images: list[tuple[str, Image.Image]],
        batch_size: int = 16,
    ) -> list[tuple[str, PredictionResult]]:
        """Run batched inference over a list of (filename, PIL Image) pairs."""
        if not named_images:
            return []

        results: list[tuple[str, PredictionResult]] = []
        for start in range(0, len(named_images), batch_size):
            chunk = named_images[start : start + batch_size]
            rgb_images = [self._prepare_rgb(img) for _, img in chunk]
            tensors = torch.stack([self.transform(img) for img in rgb_images]).to(self.device)

            t0 = time.perf_counter()
            with torch.inference_mode():
                logits = self.model(tensors)
                probs_batch = torch.softmax(logits, dim=1).cpu()
            chunk_ms = (time.perf_counter() - t0) * 1000.0
            per_image_ms = chunk_ms / len(chunk)

            for (name, _), rgb_img, probs_row in zip(chunk, rgb_images, probs_batch):
                probs_list = probs_row.tolist()
                ranked_pairs = sorted(
                    zip(self.config.class_names, probs_list),
                    key=lambda item: item[1],
                    reverse=True,
                )
                top_idx = int(torch.argmax(probs_row).item())
                results.append(
                    (
                        name,
                        PredictionResult(
                            predicted_class=self.config.class_names[top_idx],
                            confidence=float(probs_list[top_idx]),
                            probabilities={k: float(v) for k, v in ranked_pairs},
                            latency_ms=per_image_ms,
                            image_size=rgb_img.size,
                            gradcam_image=None,
                        ),
                    )
                )
        return results


@lru_cache(maxsize=1)
def get_classifier() -> MangoDiseaseClassifier:
    """Return a cached singleton MangoDiseaseClassifier instance."""
    return MangoDiseaseClassifier()
