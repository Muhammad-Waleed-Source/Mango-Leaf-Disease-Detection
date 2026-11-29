"""Gradio Blocks UI assembly and interactive callbacks."""

from __future__ import annotations

import tempfile
import time
from pathlib import Path
from typing import Any

import gradio as gr
import pandas as pd
from PIL import Image, ImageOps

from src.charts import create_benchmark_figure, create_confusion_matrix_figure
from src.config import ASSETS_DIR, MODEL_BENCHMARKS, SAMPLE_IMAGE_FILES, SAMPLES_DIR, get_sample_paths
from src.disease_info import get_disease_profile
from src.model import MangoDiseaseClassifier, get_classifier
from src.ui.components import (
    render_batch_summary_html,
    render_diagnosis_summary_card,
    render_empty_diagnosis_card,
    render_empty_pathology_card,
    render_encyclopedia_overview_html,
    render_footer_html,
    render_hero_banner,
    render_model_overview_html,
    render_pathology_guide_card,
)


def _format_benchmark_df() -> pd.DataFrame:
    """Build formatted DataFrame of verified benchmark metrics."""
    rows = []
    for item in MODEL_BENCHMARKS:
        spd = item["Inference Speed (ms/img)"]
        rows.append(
            {
                "Model": item["Model"],
                "Strategy": item["Strategy"],
                "Validation Accuracy (%)": f"{item['Validation Accuracy (%)']:.2f}%",
                "Macro F1": f"{item['Macro F1']:.4f}",
                "Training Time (s)": f"{item['Training Time (s)']:.2f}",
                "Inference Speed (ms/img)": f"{spd:.2f}" if spd is not None else "—",
            }
        )
    return pd.DataFrame(rows)


def build_app(classifier: MangoDiseaseClassifier | None = None) -> gr.Blocks:
    """Construct the multi-tab Mango Leaf Disease Detection Gradio interface."""
    clf = classifier or get_classifier()
    class_names = clf.config.class_names
    sample_items = get_sample_paths()

    def analyze_single_leaf(
        image: Image.Image | None,
        include_gradcam: bool,
        low_conf_threshold: float,
    ) -> tuple[str, dict[str, float] | None, Any, str]:
        if image is None:
            return (
                render_empty_diagnosis_card(class_names),
                None,
                gr.update(value=None, visible=include_gradcam),
                render_empty_pathology_card(),
            )

        result = clf.predict(image, include_gradcam=include_gradcam)
        summary_html = render_diagnosis_summary_card(result, low_conf_threshold=low_conf_threshold)
        pathology_html = render_pathology_guide_card(result.predicted_class)
        gradcam_update = gr.update(
            value=result.gradcam_image if include_gradcam else None,
            visible=include_gradcam,
        )
        return summary_html, result.probabilities, gradcam_update, pathology_html

    def analyze_from_upload_or_setting(
        image: Image.Image | None,
        include_gradcam: bool,
        low_conf_threshold: float,
    ) -> tuple[Any, Any, Any, Any]:
        if image is None:
            return (
                gr.update(),
                gr.update(),
                gr.update(value=None, visible=include_gradcam),
                gr.update(),
            )
        return analyze_single_leaf(image, include_gradcam, low_conf_threshold)

    def run_example_leaf(image: Image.Image | None) -> tuple[str, dict[str, float] | None, Any, str]:
        return analyze_single_leaf(image, include_gradcam=True, low_conf_threshold=0.70)

    def clear_single_leaf() -> tuple[None, str, None, Any, str]:
        return (
            None,
            render_empty_diagnosis_card(class_names),
            None,
            gr.update(value=None, visible=True),
            render_empty_pathology_card(),
        )

    def run_batch_screening(
        file_paths: list[str] | None,
    ) -> tuple[str, list[tuple[Image.Image, str]] | None, pd.DataFrame | None, Any]:
        if not file_paths:
            return (
                render_batch_summary_html([], 0.0),
                None,
                None,
                gr.update(value=None, visible=False),
            )

        named_images: list[tuple[str, Image.Image]] = []
        for raw_path in file_paths:
            path_obj = Path(raw_path)
            try:
                with Image.open(path_obj) as opened:
                    rgb = ImageOps.exif_transpose(opened).convert("RGB")
                named_images.append((path_obj.name, rgb))
            except Exception:
                continue

        if not named_images:
            return (
                '<div class="mango-alert">No readable image files were found in the uploaded batch.</div>',
                None,
                None,
                gr.update(value=None, visible=False),
            )

        t0 = time.perf_counter()
        predictions = clf.predict_batch(named_images)
        total_ms = (time.perf_counter() - t0) * 1000.0

        gallery_items: list[tuple[Image.Image, str]] = []
        table_rows: list[dict[str, Any]] = []
        img_lookup = dict(named_images)

        for filename, res in predictions:
            prof = get_disease_profile(res.predicted_class)
            caption = f"{res.predicted_class} ({res.confidence * 100:.1f}%)"
            gallery_items.append((img_lookup[filename], caption))
            table_rows.append(
                {
                    "Filename": filename,
                    "Predicted Class": res.predicted_class,
                    "Confidence (%)": round(res.confidence * 100.0, 2),
                    "Category": prof.category,
                    "Risk Level": prof.severity_level,
                    "Latency (ms)": round(res.latency_ms, 2),
                }
            )

        df = pd.DataFrame(table_rows)
        csv_path = Path(tempfile.gettempdir()) / "mango_leaf_batch_report.csv"
        df.to_csv(csv_path, index=False, encoding="utf-8")

        return (
            render_batch_summary_html(predictions, total_ms),
            gallery_items,
            df,
            gr.update(value=str(csv_path), visible=True),
        )

    def load_and_screen_samples() -> tuple[list[str], str, list[tuple[Image.Image, str]] | None, pd.DataFrame | None, Any]:
        sample_paths = [str(path) for path, _ in sample_items]
        summary_html, gallery_items, df, download_update = run_batch_screening(sample_paths)
        return sample_paths, summary_html, gallery_items, df, download_update

    def clear_batch_screening() -> tuple[None, str, None, None, Any]:
        return (
            None,
            render_batch_summary_html([], 0.0),
            None,
            None,
            gr.update(value=None, visible=False),
        )

    def inspect_disease(selected_class: str) -> tuple[str | None, str]:
        filename = SAMPLE_IMAGE_FILES.get(selected_class)
        img_path = str(SAMPLES_DIR / filename) if filename and (SAMPLES_DIR / filename).exists() else None
        return img_path, render_pathology_guide_card(selected_class, include_overview=True)

    default_guide_class = class_names[0] if class_names else "Anthracnose"
    default_guide_img, default_guide_html = inspect_disease(default_guide_class)

    with gr.Blocks(title="Mango Leaf Disease Detection", analytics_enabled=False) as demo:
        gr.HTML(render_hero_banner(clf.config.model_name, clf.config.model_id, clf.device_label))

        with gr.Tabs():
            with gr.Tab("Leaf Diagnosis"):
                with gr.Row(equal_height=False):
                    with gr.Column(scale=5, min_width=320):
                        leaf_input = gr.Image(
                            type="pil",
                            sources=["upload", "webcam", "clipboard"],
                            height=360,
                            label="Upload or Capture Mango Leaf Photo",
                        )
                        with gr.Row():
                            analyze_btn = gr.Button("Analyze Leaf", variant="primary", scale=2)
                            clear_btn = gr.Button("Clear", variant="secondary", scale=1)

                        with gr.Accordion("Diagnostic Options", open=True):
                            gradcam_toggle = gr.Checkbox(
                                value=True,
                                label="Generate Grad-CAM Focus Overlay",
                                info="Highlights leaf regions contributing most strongly to the prediction.",
                            )
                            threshold_slider = gr.Slider(
                                minimum=0.50,
                                maximum=0.95,
                                step=0.05,
                                value=0.70,
                                label="Low-Confidence Advisory Threshold",
                            )

                    with gr.Column(scale=7, min_width=360):
                        diagnosis_summary_html = gr.HTML(render_empty_diagnosis_card(class_names))
                        with gr.Row(equal_height=True):
                            prob_label = gr.Label(
                                num_top_classes=5,
                                label="Top Class Probabilities",
                                scale=1,
                            )
                            gradcam_output = gr.Image(
                                type="pil",
                                height=290,
                                label="Grad-CAM Lesion Focus (Model View)",
                                interactive=False,
                                scale=1,
                            )
                        pathology_guide_html = gr.HTML(render_empty_pathology_card())

                if sample_items:
                    gr.Examples(
                        examples=[[str(path)] for path, _ in sample_items],
                        example_labels=[label for _, label in sample_items],
                        inputs=[leaf_input],
                        outputs=[diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                        fn=run_example_leaf,
                        run_on_click=True,
                        cache_examples=False,
                        examples_per_page=8,
                        label="Curated Sample Leaves (Click any condition to run instant diagnosis)",
                    )

                analyze_btn.click(
                    fn=analyze_single_leaf,
                    inputs=[leaf_input, gradcam_toggle, threshold_slider],
                    outputs=[diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                    api_name="diagnose_leaf",
                )
                leaf_input.upload(
                    fn=analyze_from_upload_or_setting,
                    inputs=[leaf_input, gradcam_toggle, threshold_slider],
                    outputs=[diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                )
                gradcam_toggle.change(
                    fn=analyze_from_upload_or_setting,
                    inputs=[leaf_input, gradcam_toggle, threshold_slider],
                    outputs=[diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                )
                threshold_slider.release(
                    fn=analyze_from_upload_or_setting,
                    inputs=[leaf_input, gradcam_toggle, threshold_slider],
                    outputs=[diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                )
                clear_btn.click(
                    fn=clear_single_leaf,
                    inputs=[],
                    outputs=[leaf_input, diagnosis_summary_html, prob_label, gradcam_output, pathology_guide_html],
                )

            with gr.Tab("Batch Orchard Screening"):
                with gr.Row():
                    with gr.Column(scale=4, min_width=300):
                        batch_files = gr.File(
                            file_count="multiple",
                            file_types=["image"],
                            type="filepath",
                            label="Upload Multiple Leaf Images",
                        )
                        with gr.Row():
                            batch_run_btn = gr.Button("Run Batch Screening", variant="primary")
                            batch_clear_btn = gr.Button("Clear", variant="secondary")
                        sample_batch_btn = gr.Button(
                            "Load & Screen All 8 Sample Leaves",
                            variant="secondary",
                        )
                        batch_download_btn = gr.DownloadButton(
                            "Download CSV Screening Report",
                            visible=False,
                            variant="primary",
                        )

                    with gr.Column(scale=8, min_width=400):
                        batch_summary_html = gr.HTML(render_batch_summary_html([], 0.0))
                        batch_gallery = gr.Gallery(
                            columns=4,
                            height="auto",
                            object_fit="contain",
                            label="Annotated Orchard Screening Grid",
                        )
                        batch_table = gr.Dataframe(
                            label="Detailed Batch Predictions",
                            interactive=False,
                            wrap=True,
                        )

                batch_run_btn.click(
                    fn=run_batch_screening,
                    inputs=[batch_files],
                    outputs=[batch_summary_html, batch_gallery, batch_table, batch_download_btn],
                    api_name="batch_screen",
                )
                sample_batch_btn.click(
                    fn=load_and_screen_samples,
                    inputs=[],
                    outputs=[batch_files, batch_summary_html, batch_gallery, batch_table, batch_download_btn],
                )
                batch_clear_btn.click(
                    fn=clear_batch_screening,
                    inputs=[],
                    outputs=[batch_files, batch_summary_html, batch_gallery, batch_table, batch_download_btn],
                )

            with gr.Tab("Disease Encyclopedia"):
                disease_selector = gr.Radio(
                    choices=class_names,
                    value=default_guide_class,
                    label="Select Mango Leaf Condition",
                )
                with gr.Row(equal_height=False):
                    with gr.Column(scale=4, min_width=280):
                        encyclopedia_image = gr.Image(
                            value=default_guide_img,
                            type="filepath",
                            height=320,
                            interactive=False,
                            label="Reference Leaf Specimen",
                        )
                    with gr.Column(scale=8, min_width=380):
                        encyclopedia_detail_html = gr.HTML(default_guide_html)

                gr.Markdown("### All 8 MangoLeafBD Classes at a Glance")
                gr.HTML(render_encyclopedia_overview_html())

                disease_selector.change(
                    fn=inspect_disease,
                    inputs=[disease_selector],
                    outputs=[encyclopedia_image, encyclopedia_detail_html],
                    api_name="inspect_disease",
                )

            with gr.Tab("Model & Benchmarks"):
                gr.HTML(render_model_overview_html(clf.device_label))
                with gr.Row(equal_height=False):
                    benchmark_plot = gr.Plot(
                        value=create_benchmark_figure(),
                        label="Transfer Learning Architecture Comparison",
                    )
                    confusion_plot = gr.Plot(
                        value=create_confusion_matrix_figure(),
                        label="Unseen Test Set Confusion Matrix (n = 600)",
                    )
                gr.Dataframe(
                    value=_format_benchmark_df(),
                    label="Notebook Evaluation Metrics (MangoLeafBD Validation Split)",
                    interactive=False,
                    wrap=True,
                )

        gr.HTML(render_footer_html(clf.config.model_name, clf.config.best_strategy))

    return demo
