"""Reusable HTML card renderers for diagnosis, batch screening, encyclopedia, and benchmarks."""

from __future__ import annotations

import html
from typing import Iterable

from src.config import DATASET_SUMMARY, FINAL_TEST_METRICS
from src.disease_info import DISEASE_PROFILES, get_disease_profile
from src.model import PredictionResult


def render_hero_banner(model_name: str, model_id: str, device_label: str) -> str:
    """Render the top botanical application banner with live model telemetry."""
    safe_name = html.escape(model_name)
    safe_id = html.escape(model_id)
    safe_device = html.escape(device_label)
    leaf_svg = (
        '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" '
        'stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/>'
        '<path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>'
        "</svg>"
    )
    return f"""
    <div class="mango-hero">
      <div class="mango-hero-top">
        <div class="mango-brand">
          <div class="mango-emblem">{leaf_svg}</div>
          <div>
            <h1 class="mango-title">Mango Leaf Disease Detection</h1>
            <p class="mango-subtitle">
              AI-powered foliar pathology screening built on <strong>{safe_name}</strong>
              transfer learning across 8 MangoLeafBD classes, with Grad-CAM lesion localization
              and field management guidance.
            </p>
          </div>
        </div>
      </div>
      <div class="mango-pills">
        <span class="mango-pill mango-pill-accent">Backbone: {safe_name} ({safe_id})</span>
        <span class="mango-pill">Test Accuracy: {FINAL_TEST_METRICS['test_accuracy']:.2f}%</span>
        <span class="mango-pill">Macro F1: {FINAL_TEST_METRICS['macro_f1']:.4f}</span>
        <span class="mango-pill">8 Classes · 224x224 Input</span>
        <span class="mango-pill">Runtime: {safe_device}</span>
      </div>
    </div>
    """


def render_empty_diagnosis_card(class_names: Iterable[str]) -> str:
    """Render clean onboarding guidance before an image is submitted."""
    chips = "".join(f'<span class="mango-chip">{html.escape(name)}</span>' for name in class_names)
    return f"""
    <div class="mango-empty-state">
      <h3>Ready to Inspect a Mango Leaf</h3>
      <p>
        Upload a close-up leaf photo, paste from clipboard, use your webcam, or select one of the
        8 sample leaves below. For highest precision, photograph a single leaf against a clean,
        contrasting background in even daylight.
      </p>
      <div class="mango-class-chips">{chips}</div>
    </div>
    """


def render_empty_pathology_card() -> str:
    """Render placeholder guidance card before a prediction is made."""
    return """
    <div class="mango-card">
      <div class="mango-card-header">
        <div>
          <h3 class="mango-class-title" style="font-size:1.12rem;">Agronomic Pathology &amp; Action Plan</h3>
          <p class="mango-causal" style="font-style:normal;">
            Run an analysis to view visual symptom markers, causal agent details, and orchard treatment guidance.
          </p>
        </div>
      </div>
    </div>
    """


def render_diagnosis_summary_card(result: PredictionResult, low_conf_threshold: float = 0.70) -> str:
    """Render the primary diagnostic summary card for a prediction result."""
    profile = get_disease_profile(result.predicted_class)
    conf_pct = result.confidence * 100.0
    safe_class = html.escape(result.predicted_class)
    safe_category = html.escape(profile.category)
    safe_severity = html.escape(profile.severity_level)
    safe_agent = html.escape(profile.causal_agent)
    safe_summary = html.escape(profile.summary)

    low_conf_warning = ""
    if result.confidence < low_conf_threshold:
        thresh_pct = low_conf_threshold * 100.0
        low_conf_warning = f"""
        <div class="mango-alert">
          <strong>Low-Confidence Advisory ({conf_pct:.1f}% &lt; {thresh_pct:.0f}% threshold):</strong>
          The image may show early/mixed symptoms, lighting glare, or a non-mango leaf.
          Inspect the runner-up classes and Grad-CAM focus map, or retake a clearer close-up photo.
        </div>
        """

    w, h = result.image_size
    return f"""
    <div class="mango-card" style="border-left: 5px solid {profile.badge_color};">
      <div class="mango-card-header">
        <div>
          <h2 class="mango-class-title">{safe_class}</h2>
          <p class="mango-causal">Causal Agent: {safe_agent}</p>
        </div>
        <div class="mango-badge-row">
          <span class="mango-badge mango-badge-outline">{safe_category}</span>
          <span class="mango-badge" style="background:{profile.accent_bg}; color:{profile.badge_color}; border:1px solid {profile.badge_color}33;">
            {safe_severity}
          </span>
        </div>
      </div>

      <p style="margin:0; font-size:0.92rem; color:#334155; line-height:1.5;">{safe_summary}</p>

      <div class="mango-conf-block">
        <div class="mango-conf-row">
          <span class="mango-conf-label">Model Confidence</span>
          <span class="mango-conf-value" style="color:{profile.badge_color};">{conf_pct:.2f}%</span>
        </div>
        <div class="mango-progress-track">
          <div class="mango-progress-fill" style="width:{min(conf_pct, 100.0):.2f}%; background:{profile.badge_color};"></div>
        </div>
        <div class="mango-meta-strip">
          <span><strong>Inference Time:</strong> {result.latency_ms:.1f} ms</span>
          <span><strong>Source Size:</strong> {w} x {h} px</span>
          <span><strong>Model Input:</strong> 224 x 224 px</span>
        </div>
      </div>
      {low_conf_warning}
    </div>
    """


def render_pathology_guide_card(class_name: str, include_overview: bool = False) -> str:
    """Render structured visual symptoms, management steps, and prevention tips."""
    profile = get_disease_profile(class_name)
    symptoms_html = "".join(f"<li>{html.escape(item)}</li>" for item in profile.visual_symptoms)
    steps_html = "".join(f"<li>{html.escape(item)}</li>" for item in profile.management_steps)
    tips_html = "".join(f"<li>{html.escape(item)}</li>" for item in profile.prevention_tips)

    overview_block = ""
    if include_overview:
        overview_block = f"""
      <p class="mango-causal" style="margin:2px 0 8px 0;">Causal Agent: {html.escape(profile.causal_agent)}</p>
      <p style="margin:0 0 10px 0; font-size:0.92rem; color:#334155; line-height:1.5;">{html.escape(profile.summary)}</p>
        """

    return f"""
    <div class="mango-card">
      <div class="mango-card-header" style="margin-bottom:6px;">
        <div>
          <h3 class="mango-class-title" style="font-size:1.15rem;">
            Field Pathology &amp; Management Guide — {html.escape(profile.name)}
          </h3>
        </div>
        <div class="mango-badge-row">
          <span class="mango-badge" style="background:{profile.accent_bg}; color:{profile.badge_color};">
            {html.escape(profile.category)}
          </span>
          <span class="mango-badge mango-badge-outline">{html.escape(profile.severity_level)}</span>
        </div>
      </div>

      {overview_block}

      <div class="mango-conditions-note">
        <strong>Favorable Conditions:</strong> {html.escape(profile.favorable_conditions)}
      </div>

      <div class="mango-guide-grid">
        <div class="mango-guide-box">
          <h4>Key Visual Symptoms</h4>
          <ul>{symptoms_html}</ul>
        </div>
        <div class="mango-guide-box">
          <h4>Recommended Management</h4>
          <ul>{steps_html}</ul>
        </div>
        <div class="mango-guide-box">
          <h4>Orchard Prevention</h4>
          <ul>{tips_html}</ul>
        </div>
      </div>

      <div class="mango-disclaimer">
        Note: Automated predictions support field scouting and preliminary triage. Confirm severe outbreaks
        and pesticide label dosages with your local agricultural extension specialist.
      </div>
    </div>
    """


def render_batch_summary_html(results: list[tuple[str, PredictionResult]], total_ms: float) -> str:
    """Render KPI summary strip for batch screening."""
    total = len(results)
    if total == 0:
        return """
        <div class="mango-empty-state">
          <h3>Batch Orchard Screening</h3>
          <p>
            Upload multiple leaf photographs or load the 8-sample test set to screen an entire
            batch at once and export a CSV report.
          </p>
        </div>
        """

    healthy_count = sum(1 for _, r in results if r.predicted_class == "Healthy")
    diseased_count = total - healthy_count
    mean_conf = (sum(r.confidence for _, r in results) / total) * 100.0
    healthy_pct = (healthy_count / total) * 100.0

    return f"""
    <div class="mango-kpi-grid">
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Leaves Screened</div>
        <div class="mango-kpi-value">{total}</div>
        <div class="mango-kpi-sub">Total time: {total_ms:.0f} ms</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Healthy Foliage</div>
        <div class="mango-kpi-value" style="color:#15803D;">{healthy_count}</div>
        <div class="mango-kpi-sub">{healthy_pct:.1f}% of batch</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Conditions Flagged</div>
        <div class="mango-kpi-value" style="color:{'#B91C1C' if diseased_count else '#15803D'};">{diseased_count}</div>
        <div class="mango-kpi-sub">Requires attention / review</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Mean Confidence</div>
        <div class="mango-kpi-value">{mean_conf:.2f}%</div>
        <div class="mango-kpi-sub">{total_ms / total:.1f} ms / image</div>
      </div>
    </div>
    """


def render_encyclopedia_overview_html() -> str:
    """Render an 8-card quick reference directory of all MangoLeafBD classes."""
    cards: list[str] = []
    for name, prof in DISEASE_PROFILES.items():
        cards.append(
            f"""
            <div class="mango-atlas-item" style="border-top: 4px solid {prof.badge_color};">
              <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                <h4>{html.escape(name)}</h4>
                <span class="mango-badge" style="background:{prof.accent_bg}; color:{prof.badge_color}; font-size:0.72rem;">
                  {html.escape(prof.severity_level)}
                </span>
              </div>
              <div style="font-size:0.78rem; color:#64748B; font-style:italic;">{html.escape(prof.causal_agent)}</div>
              <p>{html.escape(prof.summary)}</p>
            </div>
            """
        )
    return f'<div class="mango-atlas-grid">{"".join(cards)}</div>'


def render_model_overview_html(device_label: str) -> str:
    """Render top KPI metrics for the Model & Benchmarks tab."""
    return f"""
    <div class="mango-kpi-grid">
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Test Accuracy</div>
        <div class="mango-kpi-value">{FINAL_TEST_METRICS['test_accuracy']:.2f}%</div>
        <div class="mango-kpi-sub">{FINAL_TEST_METRICS['correct_predictions']} / {FINAL_TEST_METRICS['total_test_samples']} unseen test leaves</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Macro F1 Score</div>
        <div class="mango-kpi-value">{FINAL_TEST_METRICS['macro_f1']:.4f}</div>
        <div class="mango-kpi-sub">Test Loss: {FINAL_TEST_METRICS['test_loss']:.4f}</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Gain Over Baseline</div>
        <div class="mango-kpi-value">+{FINAL_TEST_METRICS['improvement_points']:.2f} pp</div>
        <div class="mango-kpi-sub">vs. Simple CNN ({FINAL_TEST_METRICS['baseline_val_accuracy']:.2f}%)</div>
      </div>
      <div class="mango-kpi-card">
        <div class="mango-kpi-label">Dataset &amp; Runtime</div>
        <div class="mango-kpi-value">{DATASET_SUMMARY['total_images']:,}</div>
        <div class="mango-kpi-sub">{DATASET_SUMMARY['num_classes']} balanced classes · {html.escape(device_label)}</div>
      </div>
    </div>
    """


def render_footer_html(model_name: str, strategy: str) -> str:
    """Render a subtle application footer."""
    return f"""
    <div class="mango-footer">
      <div>
        <strong>Mango Leaf Disease Detection</strong> · Powered by
        <code>{html.escape(model_name)}</code> ({html.escape(strategy)})
      </div>
      <div>
        Trained on MangoLeafBD (4,000 images across 8 classes) · Decision-Support Interface
      </div>
    </div>
    """
