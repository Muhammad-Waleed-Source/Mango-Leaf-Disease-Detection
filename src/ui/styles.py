"""Custom theme and CSS styles for the Mango Leaf Disease Detection Gradio UI."""

from __future__ import annotations

import gradio as gr


def create_theme() -> gr.themes.Soft:
    """Create a botanical emerald and mango-amber Gradio theme."""
    return gr.themes.Soft(
        primary_hue="emerald",
        secondary_hue="amber",
        neutral_hue="slate",
        radius_size=gr.themes.sizes.radius_lg,
        spacing_size=gr.themes.sizes.spacing_md,
        font=[
            "Plus Jakarta Sans",
            "Segoe UI",
            "system-ui",
            "-apple-system",
            "sans-serif",
        ],
    ).set(
        button_primary_background_fill="linear-gradient(135deg, #15803D 0%, #166534 100%)",
        button_primary_background_fill_hover="linear-gradient(135deg, #166534 0%, #14532D 100%)",
        button_primary_text_color="#FFFFFF",
        button_primary_shadow="0 4px 12px rgba(21, 128, 61, 0.25)",
        block_border_width="1px",
        block_shadow="0 2px 10px rgba(15, 23, 42, 0.04)",
    )


CUSTOM_CSS = """
.gradio-container {
    max-width: 1320px !important;
    margin: 0 auto !important;
    padding-top: 14px !important;
    padding-bottom: 28px !important;
}

/* Hero Banner */
.mango-hero {
    background: linear-gradient(135deg, #064E3B 0%, #14532D 55%, #166534 100%);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 18px;
    padding: 24px 28px;
    color: #F8FAFC;
    box-shadow: 0 14px 32px -8px rgba(6, 78, 59, 0.35);
    position: relative;
    overflow: hidden;
    margin-bottom: 10px;
}

.mango-hero::after {
    content: "";
    position: absolute;
    top: -60px;
    right: -40px;
    width: 260px;
    height: 260px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(245, 158, 11, 0.24) 0%, rgba(245, 158, 11, 0) 70%);
    pointer-events: none;
}

.mango-hero-top {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-start;
    gap: 16px;
    position: relative;
    z-index: 1;
}

.mango-brand {
    display: flex;
    align-items: center;
    gap: 14px;
}

.mango-emblem {
    width: 48px;
    height: 48px;
    border-radius: 14px;
    background: linear-gradient(135deg, #22C55E 0%, #F59E0B 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.22);
    flex-shrink: 0;
}

.mango-title {
    margin: 0;
    font-size: 1.55rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #FFFFFF;
    line-height: 1.2;
}

.mango-subtitle {
    margin: 4px 0 0 0;
    font-size: 0.94rem;
    color: #D1FAE5;
    max-width: 720px;
    line-height: 1.45;
}

.mango-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 16px;
    position: relative;
    z-index: 1;
}

.mango-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: #ECFDF5;
    font-size: 0.80rem;
    font-weight: 600;
    backdrop-filter: blur(4px);
}

.mango-pill-accent {
    background: rgba(245, 158, 11, 0.22);
    border-color: rgba(251, 191, 36, 0.45);
    color: #FEF3C7;
}

/* Diagnosis & Pathology Cards */
.mango-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 18px 20px;
    color: #0F172A;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
}

.mango-card-header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 12px;
}

.mango-class-title {
    margin: 0;
    font-size: 1.45rem;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.02em;
}

.mango-causal {
    margin: 3px 0 0 0;
    font-size: 0.86rem;
    color: #475569;
    font-style: italic;
}

.mango-badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
}

.mango-badge {
    display: inline-block;
    padding: 4px 11px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.01em;
}

.mango-badge-outline {
    background: #F1F5F9;
    color: #334155;
    border: 1px solid #CBD5E1;
}

.mango-conf-block {
    margin: 12px 0;
    padding: 12px 14px;
    border-radius: 10px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
}

.mango-conf-row {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 7px;
}

.mango-conf-label {
    font-size: 0.84rem;
    font-weight: 600;
    color: #475569;
}

.mango-conf-value {
    font-size: 1.25rem;
    font-weight: 800;
    color: #0F172A;
}

.mango-progress-track {
    width: 100%;
    height: 10px;
    background: #E2E8F0;
    border-radius: 999px;
    overflow: hidden;
}

.mango-progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.35s ease;
}

.mango-meta-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    margin-top: 10px;
    font-size: 0.80rem;
    color: #64748B;
}

.mango-alert {
    margin-top: 12px;
    padding: 10px 13px;
    border-radius: 10px;
    background: #FFFBEB;
    border: 1px solid #FCD34D;
    color: #92400E;
    font-size: 0.86rem;
    line-height: 1.45;
}

/* Pathology 2-Column Details */
.mango-guide-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 14px;
    margin-top: 12px;
}

.mango-guide-box {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 11px;
    padding: 13px 15px;
}

.mango-guide-box h4 {
    margin: 0 0 8px 0;
    font-size: 0.90rem;
    font-weight: 700;
    color: #14532D;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

.mango-guide-box ul {
    margin: 0;
    padding-left: 18px;
    color: #334155;
    font-size: 0.87rem;
    line-height: 1.5;
}

.mango-guide-box li + li {
    margin-top: 5px;
}

.mango-conditions-note {
    margin-top: 12px;
    padding: 10px 13px;
    border-radius: 10px;
    background: #F0FDF4;
    border: 1px solid #BBF7D0;
    color: #14532D;
    font-size: 0.86rem;
    line-height: 1.45;
}

.mango-disclaimer {
    margin-top: 12px;
    font-size: 0.78rem;
    color: #64748B;
    border-top: 1px dashed #CBD5E1;
    padding-top: 8px;
}

/* KPI Grids */
.mango-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 12px;
    margin: 6px 0 12px 0;
}

.mango-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 16px;
    color: #0F172A;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}

.mango-kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #64748B;
}

.mango-kpi-value {
    margin-top: 4px;
    font-size: 1.42rem;
    font-weight: 800;
    color: #14532D;
}

.mango-kpi-sub {
    margin-top: 2px;
    font-size: 0.78rem;
    color: #475569;
}

/* Encyclopedia Overview Grid */
.mango-atlas-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 12px;
    margin-top: 10px;
}

.mango-atlas-item {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 16px;
    color: #0F172A;
}

.mango-atlas-item h4 {
    margin: 0 0 4px 0;
    font-size: 1.02rem;
    font-weight: 700;
    color: #0F172A;
}

.mango-atlas-item p {
    margin: 6px 0 0 0;
    font-size: 0.84rem;
    color: #475569;
    line-height: 1.45;
}

/* Empty Onboarding State */
.mango-empty-state {
    background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%);
    border: 1px dashed #CBD5E1;
    border-radius: 14px;
    padding: 24px 22px;
    color: #334155;
}

.mango-empty-state h3 {
    margin: 0 0 8px 0;
    font-size: 1.12rem;
    font-weight: 700;
    color: #0F172A;
}

.mango-empty-state p {
    margin: 0 0 12px 0;
    font-size: 0.90rem;
    line-height: 1.5;
}

.mango-class-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
}

.mango-chip {
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.79rem;
    font-weight: 600;
    background: #F0FDF4;
    color: #166534;
    border: 1px solid #BBF7D0;
}

/* Footer */
.mango-footer {
    margin-top: 18px;
    padding: 14px 18px;
    border-radius: 12px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    font-size: 0.82rem;
    color: #475569;
}

/* Tabs polish */
.tabs > .tab-nav {
    gap: 6px !important;
    border-bottom: 1px solid #E2E8F0 !important;
    padding-bottom: 4px !important;
}

.tabs > .tab-nav button {
    font-weight: 600 !important;
    border-radius: 10px 10px 0 0 !important;
}

.tabs > .tab-nav button.selected {
    color: #15803D !important;
    border-bottom: 2px solid #15803D !important;
}
"""
