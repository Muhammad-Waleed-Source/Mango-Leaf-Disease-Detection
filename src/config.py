"""Configuration, paths, and verified benchmark constants for Mango Leaf Disease Detection."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "assets"
SAMPLES_DIR = ASSETS_DIR / "samples"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

MODEL_WEIGHTS_PATH = MODELS_DIR / "best_model.pth"
MODEL_CONFIG_PATH = MODELS_DIR / "model_config.json"


@dataclass(frozen=True)
class ModelConfig:
    """Loaded model metadata from model_config.json."""

    model_name: str
    model_id: str
    num_classes: int
    class_names: list[str]
    best_strategy: str


def load_model_config(config_path: Path | None = None) -> ModelConfig:
    """Load model configuration from disk with fallback to root if moved."""
    target = config_path or MODEL_CONFIG_PATH
    if not target.exists():
        fallback = PROJECT_ROOT / "model_config.json"
        if fallback.exists():
            target = fallback
        else:
            raise FileNotFoundError(f"Model config not found at {target}")

    data: dict[str, Any] = json.loads(target.read_text(encoding="utf-8"))
    return ModelConfig(
        model_name=str(data["model_name"]),
        model_id=str(data["model_id"]),
        num_classes=int(data["num_classes"]),
        class_names=[str(name) for name in data["class_names"]],
        best_strategy=str(data["best_strategy"]),
    )


def resolve_weights_path(weights_path: Path | None = None) -> Path:
    """Resolve model checkpoint path."""
    target = weights_path or MODEL_WEIGHTS_PATH
    if not target.exists():
        fallback = PROJECT_ROOT / "best_model.pth"
        if fallback.exists():
            return fallback
        raise FileNotFoundError(f"Model weights not found at {target}")
    return target


SAMPLE_IMAGE_FILES: dict[str, str] = {
    "Anthracnose": "anthracnose.png",
    "Bacterial Canker": "bacterial_canker.png",
    "Cutting Weevil": "cutting_weevil.png",
    "Die Back": "die_back.png",
    "Gall Midge": "gall_midge.png",
    "Healthy": "healthy.png",
    "Powdery Mildew": "powdery_mildew.png",
    "Sooty Mould": "sooty_mould.png",
}


def get_sample_paths() -> list[tuple[Path, str]]:
    """Return existing curated sample image paths paired with class labels."""
    items: list[tuple[Path, str]] = []
    for label, filename in SAMPLE_IMAGE_FILES.items():
        path = SAMPLES_DIR / filename
        if path.exists():
            items.append((path, label))
    return items


# Verified evaluation constants recorded from notebooks/Mango_Leaf_Disease_Detection_using_Transfer_Learning.ipynb
DATASET_SUMMARY = {
    "name": "MangoLeafBD",
    "total_images": 4000,
    "num_classes": 8,
    "images_per_class": 500,
    "train_split": 2800,
    "val_split": 600,
    "test_split": 600,
}

FINAL_TEST_METRICS = {
    "test_accuracy": 99.83,
    "test_loss": 0.0153,
    "macro_f1": 0.9983,
    "correct_predictions": 599,
    "total_test_samples": 600,
    "baseline_val_accuracy": 91.67,
    "improvement_points": 8.33,
}

MODEL_BENCHMARKS = [
    {
        "Model": "ConvNeXtV2-Tiny",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 100.00,
        "Macro F1": 1.0000,
        "Training Time (s)": 127.99,
        "Inference Speed (ms/img)": 6.75,
    },
    {
        "Model": "ViT-B16",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 99.83,
        "Macro F1": 0.9983,
        "Training Time (s)": 210.93,
        "Inference Speed (ms/img)": 10.82,
    },
    {
        "Model": "DINOv2-ViT-S14",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 99.50,
        "Macro F1": 0.9950,
        "Training Time (s)": 576.82,
        "Inference Speed (ms/img)": 31.33,
    },
    {
        "Model": "ResNet50",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 96.00,
        "Macro F1": 0.9589,
        "Training Time (s)": 145.15,
        "Inference Speed (ms/img)": 10.26,
    },
    {
        "Model": "EfficientNetV2-S",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 93.50,
        "Macro F1": 0.9354,
        "Training Time (s)": 205.85,
        "Inference Speed (ms/img)": 9.71,
    },
    {
        "Model": "Simple CNN (Baseline)",
        "Strategy": "From Scratch",
        "Validation Accuracy (%)": 91.67,
        "Macro F1": 0.9142,
        "Training Time (s)": 128.97,
        "Inference Speed (ms/img)": None,
    },
    {
        "Model": "MobileNetV4",
        "Strategy": "Feature Extraction",
        "Validation Accuracy (%)": 87.00,
        "Macro F1": 0.8711,
        "Training Time (s)": 177.53,
        "Inference Speed (ms/img)": 4.30,
    },
]

CONFUSION_MATRIX_DATA = [
    [75, 0, 0, 0, 0, 0, 0, 0],
    [0, 75, 0, 0, 0, 0, 0, 0],
    [0, 0, 75, 0, 0, 0, 0, 0],
    [0, 0, 0, 75, 0, 0, 0, 0],
    [0, 0, 0, 0, 75, 0, 0, 0],
    [0, 0, 0, 0, 0, 75, 0, 0],
    [0, 0, 0, 0, 0, 0, 74, 1],
    [0, 0, 0, 0, 0, 0, 0, 75],
]
