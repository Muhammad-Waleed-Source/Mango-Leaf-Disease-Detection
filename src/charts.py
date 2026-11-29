"""Publication-style Matplotlib visual charts for model benchmarks and evaluation."""

from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from src.config import CONFUSION_MATRIX_DATA, MODEL_BENCHMARKS, load_model_config


def create_benchmark_figure() -> Figure:
    """Render side-by-side validation accuracy and inference latency comparison charts."""
    ordered = list(reversed(MODEL_BENCHMARKS))
    labels = [item["Model"] for item in ordered]
    accuracies = [item["Validation Accuracy (%)"] for item in ordered]

    fig, (ax_acc, ax_spd) = plt.subplots(
        1,
        2,
        figsize=(12.5, 4.8),
        dpi=160,
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )
    fig.patch.set_facecolor("#FFFFFF")

    colors_acc = [
        "#15803D" if "ConvNeXtV2" in lbl else "#94A3B8" if "Baseline" in lbl else "#4ADE80"
        for lbl in labels
    ]
    y_pos = np.arange(len(labels))
    bars = ax_acc.barh(y_pos, accuracies, color=colors_acc, height=0.62, edgecolor="none")
    ax_acc.set_yticks(y_pos)
    ax_acc.set_yticklabels(labels, fontsize=9.5, color="#1E293B", fontweight="normal")
    ax_acc.set_xlim(78, 103.5)
    ax_acc.set_xlabel("Validation Accuracy (%)", fontsize=9.5, color="#334155", fontweight="bold")
    ax_acc.set_title("Transfer Learning vs. Baseline Accuracy", fontsize=11.5, color="#0F172A", fontweight="bold", pad=12)
    ax_acc.grid(axis="x", linestyle="--", alpha=0.35, color="#CBD5E1")
    ax_acc.set_axisbelow(True)
    ax_acc.spines["top"].set_visible(False)
    ax_acc.spines["right"].set_visible(False)
    ax_acc.spines["left"].set_color("#CBD5E1")
    ax_acc.spines["bottom"].set_color("#CBD5E1")

    for bar, val, lbl in zip(bars, accuracies, labels):
        weight = "bold" if "ConvNeXtV2" in lbl else "normal"
        color = "#14532D" if "ConvNeXtV2" in lbl else "#334155"
        ax_acc.text(
            val + 0.4,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}%",
            va="center",
            ha="left",
            fontsize=8.8,
            fontweight=weight,
            color=color,
        )

    speed_items = [item for item in ordered if item["Inference Speed (ms/img)"] is not None]
    spd_labels = [item["Model"] for item in speed_items]
    speeds = [float(item["Inference Speed (ms/img)"]) for item in speed_items]
    spd_colors = ["#15803D" if "ConvNeXtV2" in lbl else "#F59E0B" if "MobileNet" in lbl else "#CBD5E1" for lbl in spd_labels]

    y_spd = np.arange(len(spd_labels))
    spd_bars = ax_spd.barh(y_spd, speeds, color=spd_colors, height=0.58, edgecolor="none")
    ax_spd.set_yticks(y_spd)
    ax_spd.set_yticklabels(spd_labels, fontsize=9.5, color="#1E293B", fontweight="normal")
    ax_spd.set_xlim(0, max(speeds) * 1.22)
    ax_spd.set_xlabel("GPU Inference Latency (ms / image, lower is faster)", fontsize=9.5, color="#334155", fontweight="bold")
    ax_spd.set_title("Model Throughput (Tesla T4)", fontsize=11.5, color="#0F172A", fontweight="bold", pad=12)
    ax_spd.grid(axis="x", linestyle="--", alpha=0.35, color="#CBD5E1")
    ax_spd.set_axisbelow(True)
    ax_spd.spines["top"].set_visible(False)
    ax_spd.spines["right"].set_visible(False)
    ax_spd.spines["left"].set_color("#CBD5E1")
    ax_spd.spines["bottom"].set_color("#CBD5E1")

    for bar, val in zip(spd_bars, speeds):
        ax_spd.text(
            val + 0.6,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.2f} ms",
            va="center",
            ha="left",
            fontsize=8.8,
            color="#334155",
        )

    fig.tight_layout(pad=1.8)
    return fig


def create_confusion_matrix_figure() -> Figure:
    """Render the ConvNeXtV2-Tiny unseen test-set confusion matrix (600 images)."""
    cfg = load_model_config()
    matrix = np.array(CONFUSION_MATRIX_DATA, dtype=int)
    classes = cfg.class_names

    fig, ax = plt.subplots(figsize=(8.6, 6.8), dpi=160)
    fig.patch.set_facecolor("#FFFFFF")

    im = ax.imshow(matrix, interpolation="nearest", cmap="Greens", vmin=0, vmax=75)
    cbar = fig.colorbar(im, ax=ax, fraction=0.042, pad=0.03)
    cbar.ax.tick_params(labelsize=8.5, colors="#334155")
    cbar.outline.set_edgecolor("#E2E8F0")

    ax.set_xticks(np.arange(len(classes)))
    ax.set_yticks(np.arange(len(classes)))
    ax.set_xticklabels(classes, rotation=32, ha="right", fontsize=9, color="#1E293B")
    ax.set_yticklabels(classes, fontsize=9, color="#1E293B")
    ax.set_xlabel("Predicted Class", fontsize=10, color="#0F172A", fontweight="bold", labelpad=8)
    ax.set_ylabel("Actual Class", fontsize=10, color="#0F172A", fontweight="bold", labelpad=8)
    ax.set_title(
        "Test Set Confusion Matrix (599 / 600 Correct · 99.83% Accuracy)",
        fontsize=11.5,
        color="#0F172A",
        fontweight="bold",
        pad=14,
    )

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val = matrix[i, j]
            text_color = "#FFFFFF" if val >= 40 else ("#B45309" if val > 0 else "#94A3B8")
            font_weight = "bold" if val > 0 else "normal"
            ax.text(j, i, f"{val}", ha="center", va="center", color=text_color, fontsize=9.5, fontweight=font_weight)

    for spine in ax.spines.values():
        spine.set_edgecolor("#E2E8F0")

    fig.tight_layout(pad=1.5)
    return fig
