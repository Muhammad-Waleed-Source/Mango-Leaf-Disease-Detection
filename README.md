# Mango Leaf Disease Detection

An interactive Gradio web application for automated diagnosis of mango leaf diseases and pests using a **ConvNeXtV2-Tiny** transfer-learning model trained on the **MangoLeafBD** dataset (4,000 images across 8 classes, achieving **99.83% test accuracy** and **0.9983 Macro F1**).

## Project Structure

```text
Mango Leaf Disease Detection/
├── app.py                              # Application entry point
├── requirements.txt                    # Python dependencies
├── README.md                           # Documentation & usage guide
├── assets/
│   └── samples/                        # Curated sample leaf images (all 8 classes)
├── models/
│   ├── best_model.pth                  # Trained ConvNeXtV2-Tiny weights
│   └── model_config.json               # Model ID and class label mapping
├── notebooks/
│   └── Mango_Leaf_Disease_Detection_using_Transfer_Learning.ipynb
├── src/
│   ├── __init__.py
│   ├── config.py                       # Paths, model config loader, benchmark metrics
│   ├── disease_info.py                 # Agronomic pathology & management database
│   ├── model.py                        # Model loader, inference engine, Grad-CAM
│   ├── charts.py                       # Benchmark & confusion matrix plots
│   └── ui/
│       ├── __init__.py
│       ├── styles.py                   # Botanical Gradio 6 theme & custom CSS
│       ├── components.py               # Diagnostic HTML card renderers
│       └── app_layout.py               # Multi-tab Gradio Blocks layout & events
└── tests/
    ├── __init__.py
    └── test_app.py                     # Automated inference, Grad-CAM, and UI smoke tests
```

## Features

- **Single Leaf Diagnosis**: Upload, paste, capture via webcam, or click any of the 8 sample leaves for real-time classification, full class probabilities, low-confidence warnings, and **Grad-CAM** lesion focus localization.
- **Batch Orchard Screening**: Screen multiple leaf photos simultaneously, inspect an annotated thumbnail gallery, view detailed confidence tables, and download a CSV screening report.
- **Disease Encyclopedia**: Browse visual symptoms, causal agents, favorable environmental conditions, and management/prevention guidance for all 8 classes (`Anthracnose`, `Bacterial Canker`, `Cutting Weevil`, `Die Back`, `Gall Midge`, `Healthy`, `Powdery Mildew`, and `Sooty Mould`).
- **Model & Benchmarks**: Review model accuracy comparisons (`ConvNeXtV2-Tiny`, `ViT-B16`, `DINOv2-ViT-S14`, `ResNet50`, `EfficientNetV2-S`, `MobileNetV4`, and baseline `Simple CNN`) and the 600-image test confusion matrix.

## Setup & Run

```bash
pip install -r requirements.txt
python app.py
```

The Gradio interface launches locally at `http://127.0.0.1:7860` (configurable via `GRADIO_SERVER_NAME` / `GRADIO_SERVER_PORT`).

## Running Tests

```bash
python -m unittest discover -s tests -v
```
