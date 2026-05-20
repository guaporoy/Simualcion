import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="Colombia comparte Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# ESTILOS VISUALES
# =====================================================

st.markdown("""
<style>
    :root {
        --bg-main: #f3f6fb;
        --bg-panel: #ffffff;
        --primary: #003893;
        --secondary: #1e293b;
        --muted: #64748b;
        --border: #d8dee9;
        --accent: #2563eb;
        --accent-soft: #eff6ff;
        --success: #166534;
        --success-soft: #f0fdf4;
        --warning: #92400e;
        --warning-soft: #fffbeb;
        --danger: #991b1b;
        --danger-soft: #fef2f2;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main {
        background-color: var(--bg-main);
    }

    div[data-testid="stSidebar"] {
        background-color: #003893;
        color: white;
    }

    div[data-testid="stSidebar"] * {
        color: white;
    }

    div[data-testid="stSidebar"] .stSlider label,
    div[data-testid="stSidebar"] .stSelectbox label {
        color: white !important;
        font-weight: 600;
    }

    .hero {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
        color: white;
        padding: 34px 38px;
        border-radius: 24px;
        margin-bottom: 24px;
        box-shadow: 0 18px 45px rgba(15, 23, 42, 0.20);
    }

    .hero h1 {
        font-size: 44px;
        font-weight: 850;
        margin: 0 0 8px 0;
        letter-spacing: -0.03em;
        color: white;
    }

    .hero p {
        font-size: 18px;
        color: #dbeafe;
        margin: 0;
        max-width: 900px;
        line-height: 1.55;
    }

    .section-title {
        font-size: 28px;
        font-weight: 800;
        color: var(--primary);
        margin-bottom: 8px;
        letter-spacing: -0.02em;
    }

    .section-subtitle {
        font-size: 16px;
        color: var(--muted);
        margin-bottom: 22px;
        line-height: 1.55;
    }

    .metric-card {
        background: var(--bg-panel);
        padding: 22px 22px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.07);
        border: 1px solid var(--border);
        min-height: 132px;
    }

    .metric-card .label {
        font-size: 13px;
        text-transform: uppercase;
        letter-spacing: .08em;
        color: var(--muted);
        font-weight: 700;
        margin-bottom: 10px;
    }

    .metric-card .value {
        font-size: 32px;
        font-weight: 850;
        color: var(--primary);
        margin-bottom: 4px;
        line-height: 1.1;
    }

    .metric-card .detail {
        font-size: 13px;
        color: var(--muted);
        line-height: 1.35;
    }

    .sim-info-card {
        background: var(--bg-panel);
        padding: 20px 22px;
        border-radius: 16px;
        border: 1px solid var(--border);
        margin-bottom: 12px;
    }

    .sim-info-card .sim-label {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: .08em;
        color: var(--muted);
        font-weight: 700;
        margin-bottom: 6px;
    }

    .sim-info-card .sim-value {
        font-size: 26px;
        font-weight: 800;
        color: var(--primary);
        line-height: 1.1;
    }

    .panel {
        background-color: var(--bg-panel);
        border: 1px solid var(--border);
        border-radius: 22px;
        padding: 26px;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
        margin-bottom: 22px;
    }

    .panel-dark {
        background: linear-gradient(135deg, #0f172a 10%, #172554 90%);
        color: white;
        border-radius: 22px;
        padding: 26px;
        box-shadow: 0 14px 36px rgba(15, 23, 42, 0.18);
        margin-bottom: 22px;
    }

    .panel-dark h3 {
        color: white;
        margin-top: 0;
    }

    .panel-dark p {
        color: #dbeafe;
        line-height: 1.55;
    }

    .status-success {
        background-color: var(--success-soft);
        color: var(--success);
        padding: 18px;
        border-radius: 18px;
        border: 1px solid #bbf7d0;
        min-height: 112px;
    }

    .status-warning {
        background-color: var(--warning-soft);
        color: var(--warning);
        padding: 18px;
        border-radius: 18px;
        border: 1px solid #fde68a;
        min-height: 112px;
    }

    .status-danger {
        background-color: var(--danger-soft);
        color: var(--danger);
        padding: 18px;
        border-radius: 18px;
        border: 1px solid #fecaca;
        min-height: 112px;
    }

    .diagnostic {
        background-color: #f8fafc;
        border-left: 6px solid #2563eb;
        border-radius: 0 16px 16px 0;
        padding: 22px 24px;
        color: #003893;
        margin: 16px 0 22px 0;
    }

    .recommendation {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 20px;
        padding: 26px;
        color: #003893;
        margin-top: 18px;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.05);
    }

    .recommendation h3 {
        color: #003893;
        margin-top: 0;
    }

    .small-note {
        font-size: 14px;
        color: var(--muted);
        line-height: 1.5;
    }

    .step-box {
        background: #ffffff;
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 18px;
        min-height: 130px;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
    }

    .step-number {
        font-size: 13px;
        color: #2563eb;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .08em;
        margin-bottom: 8px;
    }

    .step-title {
        font-size: 18px;
        color: #003893;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .step-text {
        font-size: 14px;
        color: #64748b;
        line-height: 1.5;
    }

    div.stButton > button {
        border-radius: 14px;
        border: 1px solid #1d4ed8;
        background: #1d4ed8;
        color: white;
        font-weight: 800;
        padding: 0.8rem 1rem;
        width: 100%;
    }

    div.stButton > button:hover {
        border: 1px solid #1e40af;
        background: #1e40af;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# DATOS BASE DEL MODELO
# =====================================================

recorridos = [
   
["S0","S1","S3","S4","S6","S9","S11","S13","S15","S18","S20","S22","S24","S26","S29","S31","S30","S28","S25","S23","S21","S19","S16","S14","S33"],
["S0","S2","S4","S5","S7","S10","S12","S14","S16","S19","S21","S23","S25","S27","S30","S31","S29","S26","S24","S22","S20","S18","S17","S15","S32"],
["S0","S3","S5","S6","S8","S11","S13","S15","S17","S20","S22","S24","S26","S28","S31","S30","S29","S27","S25","S23","S21","S18","S16","S14","S33"],
["S0","S4","S6","S7","S9","S12","S14","S16","S18","S21","S23","S25","S27","S29","S31","S30","S28","S26","S24","S22","S19","S17","S15","S13","S32"],
["S0","S5","S7","S8","S10","S13","S15","S17","S19","S22","S24","S26","S28","S30","S31","S29","S27","S25","S23","S20","S18","S16","S14","S12","S33"],
["S0","S6","S8","S9","S11","S14","S16","S18","S20","S23","S25","S27","S29","S31","S30","S28","S26","S24","S21","S19","S17","S15","S13","S11","S32"],
["S0","S1","S4","S7","S8","S11","S14","S17","S20","S23","S26","S29","S31","S30","S27","S24","S22","S19","S16","S13","S10","S9","S6","S5","S33"],
["S0","S2","S5","S8","S9","S12","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S14","S11","S10","S7","S6","S4","S32"],
["S0","S3","S6","S9","S10","S13","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S12","S11","S8","S7","S5","S4","S33"],
["S0","S4","S7","S10","S11","S14","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S13","S12","S9","S8","S6","S5","S3","S32"],
["S0","S5","S8","S11","S12","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S14","S13","S10","S9","S7","S6","S4","S33"],
["S0","S6","S9","S12","S13","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S14","S11","S10","S8","S7","S5","S3","S32"],
["S0","S7","S10","S13","S14","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S15","S12","S11","S9","S8","S6","S4","S3","S33"],
["S0","S8","S11","S14","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S16","S13","S12","S10","S9","S7","S5","S4","S32"],
["S0","S9","S12","S15","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S17","S14","S13","S11","S10","S8","S6","S5","S3","S33"],
["S0","S10","S13","S16","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S18","S15","S14","S12","S11","S9","S7","S6","S4","S3","S32"],
["S0","S11","S14","S17","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S19","S16","S15","S13","S12","S10","S8","S7","S5","S4","S33"],
["S0","S12","S15","S18","S19","S22","S25","S28","S31","S30","S27","S24","S21","S20","S17","S16","S14","S13","S11","S9","S8","S6","S5","S3","S32"],
["S0","S13","S16","S19","S20","S23","S26","S29","S31","S28","S25","S22","S21","S18","S17","S15","S14","S12","S10","S9","S7","S6","S4","S3","S33"],
["S0","S14","S17","S20","S21","S24","S27","S30","S31","S29","S26","S23","S22","S19","S18","S16","S15","S13","S11","S10","S8","S7","S5","S4","S32"],
["S0","S15","S18","S21","S22","S25","S28","S31","S30","S27","S24","S23","S20","S19","S17","S16","S14","S12","S11","S9","S8","S6","S4","S3","S33"],
["S0","S16","S19","S22","S23","S26","S29","S31","S28","S25","S24","S21","S20","S18","S17","S15","S13","S12","S10","S9","S7","S5","S4","S2","S32"],
["S0","S17","S20","S23","S24","S27","S30","S31","S29","S26","S25","S22","S21","S19","S18","S16","S14","S13","S11","S10","S8","S6","S5","S3","S33"],
["S0","S18","S21","S24","S25","S28","S31","S30","S27","S26","S23","S22","S20","S19","S17","S15","S14","S12","S11","S9","S7","S6","S4","S2","S32"],
["S0","S19","S22","S25","S26","S29","S31","S28","S27","S24","S23","S21","S20","S18","S16","S15","S13","S12","S10","S8","S7","S5","S4","S2","S33"],
["S0","S20","S23","S26","S27","S30","S31","S29","S28","S25","S24","S22","S21","S19","S17","S16","S14","S13","S11","S9","S8","S6","S5","S3","S33"],
["S0","S21","S24","S27","S28","S31","S30","S29","S26","S25","S23","S22","S20","S18","S17","S15","S14","S12","S10","S9","S7","S6","S4","S2","S32"],
["S0","S22","S25","S28","S29","S31","S30","S27","S26","S24","S23","S21","S19","S18","S16","S15","S13","S12","S10","S8","S7","S5","S4","S2","S33"],
["S0","S23","S26","S29","S30","S31","S28","S27","S25","S24","S22","S20","S19","S17","S16","S14","S13","S11","S9","S8","S6","S5","S3","S1","S32"],
["S0","S24","S27","S30","S31","S29","S28","S26","S25","S23","S21","S20","S18","S17","S15","S14","S12","S11","S9","S7","S6","S4","S3","S1","S33"],
["S0","S25","S28","S31","S30","S29","S27","S26","S24","S22","S21","S19","S18","S16","S15","S13","S12","S10","S8","S7","S5","S4","S2","S1","S32"],
["S0","S26","S29","S31","S28","S27","S25","S23","S22","S20","S19","S17","S16","S14","S13","S11","S10","S8","S6","S5","S3","S2","S1","S4","S33"],
["S0","S27","S30","S31","S29","S28","S26","S24","S23","S21","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S4","S3","S1","S5","S32"],
["S0","S28","S31","S30","S29","S27","S25","S24","S22","S21","S19","S18","S16","S15","S13","S12","S10","S9","S7","S6","S4","S2","S1","S5","S33"],
["S0","S29","S31","S30","S28","S26","S25","S23","S22","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S1","S4","S32"],
["S0","S1","S6","S8","S12","S14","S18","S20","S24","S26","S30","S31","S29","S27","S23","S21","S17","S15","S11","S9","S7","S5","S3","S2","S33"],
["S0","S2","S7","S9","S13","S15","S19","S21","S25","S27","S31","S30","S28","S26","S22","S20","S16","S14","S10","S8","S6","S4","S3","S1","S32"],
["S0","S3","S8","S10","S14","S16","S20","S22","S26","S28","S31","S29","S27","S25","S21","S19","S15","S13","S11","S9","S7","S5","S4","S2","S33"],
["S0","S4","S9","S11","S15","S17","S21","S23","S27","S29","S31","S30","S28","S26","S22","S20","S18","S16","S12","S10","S8","S6","S5","S3","S32"],
["S0","S5","S10","S12","S16","S18","S22","S24","S28","S30","S31","S29","S27","S25","S23","S21","S19","S17","S13","S11","S9","S7","S6","S4","S33"],
["S0","S6","S11","S13","S17","S19","S23","S25","S29","S31","S30","S28","S26","S24","S22","S20","S18","S16","S14","S12","S10","S8","S7","S5","S32"],
["S0","S7","S12","S14","S18","S20","S24","S26","S30","S31","S29","S27","S25","S23","S21","S19","S17","S15","S13","S11","S9","S8","S6","S4","S33"],
["S0","S8","S13","S15","S19","S21","S25","S27","S31","S30","S28","S26","S24","S22","S20","S18","S16","S14","S12","S10","S9","S7","S5","S3","S32"],
["S0","S9","S14","S16","S20","S22","S26","S28","S31","S29","S27","S25","S23","S21","S19","S17","S15","S13","S11","S10","S8","S6","S4","S2","S33"],
["S0","S10","S15","S17","S21","S23","S27","S29","S31","S30","S28","S26","S24","S22","S20","S18","S16","S14","S12","S11","S9","S7","S5","S3","S32"],
["S0","S11","S16","S18","S22","S24","S28","S30","S31","S29","S27","S25","S23","S21","S19","S17","S15","S13","S12","S10","S8","S6","S4","S2","S33"],
["S0","S12","S17","S19","S23","S25","S29","S31","S30","S28","S26","S24","S22","S20","S18","S16","S14","S13","S11","S9","S7","S5","S3","S1","S32"],
["S0","S13","S18","S20","S24","S26","S30","S31","S29","S27","S25","S23","S21","S19","S17","S15","S14","S12","S10","S8","S6","S5","S3","S1","S33"],
["S0","S14","S19","S21","S25","S27","S31","S30","S28","S26","S24","S22","S20","S18","S16","S15","S13","S11","S9","S7","S6","S4","S2","S1","S32"],
["S0","S15","S20","S22","S26","S28","S31","S29","S27","S25","S23","S21","S19","S17","S16","S14","S12","S10","S8","S7","S5","S3","S2","S1","S33"],
["S0","S1","S2","S3","S4","S5","S6","S7","S8","S9","S10","S11","S12","S13","S14","S15","S16","S17","S18","S19","S20","S21","S22","S23","S33"],
["S0","S2","S4","S6","S8","S10","S12","S14","S16","S18","S20","S22","S24","S26","S28","S30","S31","S29","S27","S25","S23","S21","S19","S17","S32"],
["S0","S3","S5","S7","S9","S11","S13","S15","S17","S19","S21","S23","S25","S27","S29","S31","S30","S28","S26","S24","S22","S20","S18","S16","S33"],
["S0","S1","S3","S5","S7","S9","S11","S13","S15","S17","S19","S21","S23","S25","S27","S29","S31","S30","S28","S26","S24","S22","S20","S18","S32"],
["S0","S4","S5","S6","S7","S8","S9","S10","S11","S12","S13","S14","S15","S16","S17","S18","S19","S20","S21","S22","S23","S24","S25","S26","S33"],
["S0","S2","S3","S5","S6","S8","S9","S11","S12","S14","S15","S17","S18","S20","S21","S23","S24","S26","S27","S29","S30","S31","S28","S25","S32"],
["S0","S1","S4","S7","S10","S13","S16","S19","S22","S25","S28","S31","S30","S29","S27","S26","S24","S23","S21","S20","S18","S17","S15","S14","S33"],
["S0","S3","S4","S6","S7","S9","S10","S12","S13","S15","S16","S18","S19","S21","S22","S24","S25","S27","S28","S30","S31","S29","S26","S23","S32"],
["S0","S5","S6","S7","S8","S9","S10","S11","S12","S13","S14","S15","S16","S17","S18","S19","S20","S21","S22","S23","S24","S25","S26","S27","S33"],
["S0","S2","S5","S8","S11","S14","S17","S20","S23","S26","S29","S31","S30","S28","S27","S25","S24","S22","S21","S19","S18","S16","S15","S13","S32"],
["S0","S1","S2","S5","S8","S9","S12","S15","S18","S21","S24","S27","S30","S31","S29","S28","S26","S25","S23","S22","S20","S19","S17","S16","S33"],
["S0","S4","S8","S12","S16","S20","S24","S28","S31","S30","S29","S27","S26","S25","S23","S22","S21","S19","S18","S17","S15","S14","S13","S11","S32"],
["S0","S3","S6","S9","S12","S15","S18","S21","S24","S27","S30","S31","S29","S28","S26","S25","S23","S22","S20","S19","S17","S16","S14","S13","S33"],
["S0","S1","S5","S9","S13","S17","S21","S25","S29","S31","S30","S28","S27","S26","S24","S23","S22","S20","S19","S18","S16","S15","S14","S12","S32"],
["S0","S2","S6","S10","S14","S18","S22","S26","S30","S31","S29","S28","S27","S25","S24","S23","S21","S20","S19","S17","S16","S15","S13","S12","S33"],
["S0","S4","S7","S10","S13","S16","S19","S22","S25","S28","S31","S30","S29","S27","S26","S24","S23","S21","S20","S18","S17","S15","S14","S12","S32"],
["S0","S1","S6","S11","S16","S21","S26","S31","S30","S29","S28","S27","S25","S24","S23","S22","S20","S19","S18","S17","S15","S14","S13","S12","S33"],
["S0","S2","S7","S12","S17","S22","S27","S31","S30","S29","S28","S26","S25","S24","S23","S21","S20","S19","S18","S16","S15","S14","S13","S11","S32"],
["S0","S3","S8","S13","S18","S23","S28","S31","S30","S29","S27","S26","S25","S24","S22","S21","S20","S19","S17","S16","S15","S14","S12","S11","S33"],
["S0","S4","S9","S14","S19","S24","S29","S31","S30","S28","S27","S26","S25","S23","S22","S21","S20","S18","S17","S16","S15","S13","S12","S11","S32"],
["S0","S5","S10","S15","S20","S25","S30","S31","S29","S28","S27","S26","S24","S23","S22","S21","S19","S18","S17","S16","S14","S13","S12","S11","S33"],
["S0","S1","S4","S5","S8","S9","S12","S13","S16","S17","S20","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S19","S18","S32"],
["S0","S2","S5","S6","S9","S10","S13","S14","S17","S18","S21","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S16","S33"],
["S0","S3","S6","S7","S10","S11","S14","S15","S18","S19","S22","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S17","S16","S32"],
["S0","S4","S7","S8","S11","S12","S15","S16","S19","S20","S23","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S18","S17","S14","S33"],
["S0","S5","S8","S9","S12","S13","S16","S17","S20","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S19","S18","S15","S14","S32"],
["S0","S6","S9","S10","S13","S14","S17","S18","S21","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S16","S15","S12","S33"],
["S0","S7","S10","S11","S14","S15","S18","S19","S22","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S17","S16","S13","S12","S32"],
["S0","S8","S11","S12","S15","S16","S19","S20","S23","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S18","S17","S14","S13","S10","S33"],
["S0","S9","S12","S13","S16","S17","S20","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S19","S18","S15","S14","S11","S10","S32"],
["S0","S10","S13","S14","S17","S18","S21","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S16","S15","S12","S11","S9","S33"],
["S0","S11","S14","S15","S18","S19","S22","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S17","S16","S13","S12","S10","S9","S32"],
["S0","S12","S15","S16","S19","S20","S23","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S18","S17","S14","S13","S11","S10","S8","S33"],
["S0","S13","S16","S17","S20","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S19","S18","S15","S14","S12","S11","S9","S8","S32"],
["S0","S14","S17","S18","S21","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S16","S15","S13","S12","S10","S9","S7","S33"],
["S0","S15","S18","S19","S22","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S17","S16","S14","S13","S11","S10","S8","S7","S32"],
["S0","S16","S19","S20","S23","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S18","S17","S15","S14","S12","S11","S9","S8","S6","S33"],
["S0","S17","S20","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S19","S18","S16","S15","S13","S12","S10","S9","S7","S6","S32"],
["S0","S18","S21","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S17","S16","S14","S13","S11","S10","S8","S7","S5","S33"],
["S0","S19","S22","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S32"],
["S0","S20","S23","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S19","S18","S16","S15","S13","S12","S10","S9","S7","S6","S4","S33"],
["S0","S21","S24","S25","S28","S29","S31","S30","S27","S26","S23","S22","S20","S19","S17","S16","S14","S13","S11","S10","S8","S7","S5","S4","S32"],
["S0","S22","S25","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S33"],
["S0","S23","S26","S27","S30","S31","S29","S28","S25","S24","S21","S20","S18","S17","S16","S15","S13","S12","S10","S9","S7","S6","S4","S3","S32"],
["S0","S24","S27","S28","S31","S30","S29","S26","S25","S22","S21","S19","S18","S17","S16","S14","S13","S11","S10","S8","S7","S5","S4","S2","S33"],
["S0","S25","S28","S29","S31","S30","S27","S26","S23","S22","S20","S19","S17","S16","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S32"],
["S0","S26","S29","S30","S31","S28","S27","S24","S23","S20","S19","S18","S17","S15","S14","S13","S12","S10","S9","S7","S6","S4","S3","S1","S33"],
["S0","S27","S30","S31","S29","S28","S25","S24","S21","S20","S18","S17","S16","S15","S13","S12","S11","S10","S8","S7","S5","S4","S2","S1","S32"],
["S0","S28","S31","S30","S29","S26","S25","S22","S21","S19","S18","S17","S16","S14","S13","S11","S10","S9","S8","S6","S5","S3","S2","S1","S33"],
["S0","S29","S31","S30","S27","S26","S23","S22","S20","S19","S17","S16","S15","S14","S12","S11","S10","S8","S7","S6","S4","S3","S2","S1","S32"],
["S0","S1","S4","S6","S9","S12","S15","S18","S21","S24","S27","S30","S31","S28","S25","S22","S19","S16","S13","S10","S7","S5","S3","S2","S33"],
["S0","S2","S5","S7","S10","S13","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S12","S9","S6","S4","S3","S1","S32"],
["S0","S3","S6","S8","S11","S14","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S13","S10","S7","S5","S4","S2","S1","S33"],
["S0","S4","S7","S9","S12","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S14","S11","S8","S6","S5","S3","S2","S32"],
["S0","S5","S8","S10","S13","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S12","S9","S7","S6","S4","S3","S1","S33"],
["S0","S6","S9","S11","S14","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S13","S10","S8","S7","S5","S4","S2","S1","S32"],
["S0","S7","S10","S12","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S14","S11","S9","S8","S6","S5","S3","S2","S33"],
["S0","S8","S11","S13","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S12","S10","S9","S7","S6","S4","S3","S1","S32"],
["S0","S9","S12","S14","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S13","S11","S10","S8","S7","S5","S4","S2","S1","S33"],
["S0","S10","S13","S15","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S14","S12","S11","S9","S8","S6","S5","S3","S2","S32"],
["S0","S11","S14","S16","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S15","S13","S12","S10","S9","S7","S6","S4","S3","S1","S33"],
["S0","S12","S15","S17","S20","S23","S26","S29","S31","S28","S25","S22","S19","S16","S14","S13","S11","S10","S8","S7","S5","S4","S2","S1","S32"],
["S0","S13","S16","S18","S21","S24","S27","S30","S31","S29","S26","S23","S20","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S33"],
["S0","S14","S17","S19","S22","S25","S28","S31","S30","S27","S24","S21","S18","S16","S15","S13","S12","S10","S9","S7","S6","S4","S3","S1","S32"],
["S0","S15","S18","S20","S23","S26","S29","S31","S28","S25","S22","S19","S17","S16","S14","S13","S11","S10","S8","S7","S5","S4","S2","S1","S33"],
["S0","S16","S19","S21","S24","S27","S30","S31","S29","S26","S23","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S32"],
["S0","S17","S20","S22","S25","S28","S31","S30","S27","S24","S21","S19","S18","S16","S15","S13","S12","S10","S9","S7","S6","S4","S3","S1","S33"],
["S0","S18","S21","S23","S26","S29","S31","S28","S25","S22","S20","S19","S17","S16","S14","S13","S11","S10","S8","S7","S5","S4","S2","S1","S32"],
["S0","S19","S22","S24","S27","S30","S31","S29","S26","S23","S21","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S33"],
["S0","S20","S23","S25","S28","S31","S30","S27","S24","S22","S21","S19","S18","S16","S15","S13","S12","S10","S9","S7","S6","S4","S3","S1","S32"],
["S0","S21","S24","S26","S29","S31","S28","S25","S23","S22","S20","S19","S17","S16","S14","S13","S11","S10","S8","S7","S5","S4","S2","S1","S33"],
["S0","S22","S25","S27","S30","S31","S29","S26","S24","S23","S21","S20","S18","S17","S15","S14","S12","S11","S9","S8","S6","S5","S3","S2","S32"],
["S0","S10","S11","S13","S33"],
["S0","S3","S11","S16","S33"],
["S0","S1","S11","S13","S15","S33"],
["S0","S2","S3","S16","S18","S33"],
["S0","S8","S11","S16","S18","S33"],
["S0","S1","S3","S11","S13","S15","S33"],
["S0","S4","S3","S11","S16","S18","S33"],
["S0","S5","S3","S23","S29","S30","S33"],
["S0","S6","S3","S23","S29","S31","S33"],
["S0","S1","S3","S11","S13","S15","S16","S33"],
["S0","S2","S3","S23","S24","S27","S29","S33"],
["S0","S7","S3","S11","S13","S16","S18","S33"],
["S0","S8","S3","S23","S24","S29","S30","S33"],
["S0","S9","S3","S23","S24","S29","S31","S33"],
["S0","S1","S3","S11","S13","S15","S16","S18","S33"],
["S0","S2","S3","S23","S24","S25","S29","S30","S33"],
["S0","S4","S3","S23","S24","S25","S29","S31","S33"],
["S0","S5","S3","S11","S13","S15","S16","S18","S33"],
["S0","S6","S3","S23","S24","S27","S29","S30","S33"],
["S0","S7","S3","S23","S24","S27","S29","S31","S33"],
["S0","S1","S2","S3","S11","S13","S15","S16","S18","S33"],
["S0","S1","S3","S23","S24","S25","S27","S29","S30","S33"],
["S0","S2","S3","S23","S24","S25","S27","S29","S31","S33"],
["S0","S4","S5","S3","S11","S13","S15","S16","S18","S33"],
["S0","S6","S7","S3","S23","S24","S25","S27","S29","S33"],
["S0","S8","S9","S3","S11","S13","S15","S16","S18","S33"],
["S0","S1","S3","S23","S24","S25","S26","S29","S30","S33"],
["S0","S2","S3","S23","S24","S25","S26","S29","S31","S33"],
["S0","S5","S6","S3","S23","S24","S27","S29","S30","S33"],
["S0","S7","S8","S3","S23","S24","S27","S29","S31","S33"]
]

estados = ["S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7",
    "S8", "S9", "S10", "S11", "S12", "S13", "S14", "S15",
    "S16", "S17", "S18", "S19", "S20", "S21", "S22", "S23",
    "S24", "S25", "S26", "S27", "S28", "S29", "S30", "S31",
    "S32", "S33"]

nombres_estados = {
     "S0":"Inicio",
    "S1":"Ver info",
    "S2":"Ver mision vision",
    "S3":"Explorar programas",
    "S4":"Ver EDIFICA",
    "S5":"Ver testimonios",
    "S6":"Ver redes sociales",
    "S7":"Ver top speakers",
    "S8":"Ver noticias",
    "S9":"Ver comunidad",
    "S10":"Donar",
    "S11":"Interesado",
    "S12":"No interesado",
    "S13":"Registro",
    "S14":"Error registro",
    "S15":"Registro exitoso",
    "S16":"Login",
    "S17":"Error login",
    "S18":"Acceso",
    "S19":"Completar perfil",
    "S20":"Subir documentos",
    "S21":"Error documentos",
    "S22":"Validacion datos",
    "S23":"Programa",
    "S24":"Inicio capacitacion",
    "S25":"Mentor",
    "S26":"Desarrollo idea",
    "S27":"Evaluacion",
    "S28":"Rechazado",
    "S29":"Aprobado",
    "S30":"Emprendimiento",
    "S31":"Empleado",
    "S32":"Abandono",
    "S33":"Exito"
}

descripciones_estados = {
    "S0": "Pantalla inicial donde el usuario ingresa al sistema o plataforma.",    
    "S1": "El usuario consulta información general sobre la organización o plataforma.",
    "S2": "El usuario revisa la misión y visión institucional para conocer los objetivos del proyecto.",
    "S3": "El usuario explora los programas, cursos o servicios disponibles.",
    "S4": "El usuario consulta información relacionada con el programa EDIFICA.",
    "S5": "El usuario visualiza testimonios o experiencias de otros usuarios.",
    "S6": "El usuario accede a las redes sociales oficiales de la organización.",
    "S7": "El usuario revisa información sobre conferencistas o speakers destacados.",
    "S8": "El usuario consulta noticias, novedades o eventos recientes.",
    "S9": "El usuario explora la comunidad o red de participantes vinculados al sistema.",
    "S10": "El usuario realiza o intenta realizar una donación dentro de la plataforma.",
    "S11": "Estado que representa que el usuario mostró interés en continuar con el proceso.",
    "S12": "Estado que representa que el usuario perdió interés o decidió no continuar.",
    "S13": "El usuario inicia el proceso de registro dentro de la plataforma.",
    "S14": "Se presenta un error durante el proceso de registro del usuario.",
    "S15": "El registro del usuario fue completado exitosamente.",
    "S16": "El usuario intenta iniciar sesión en el sistema.",
    "S17": "Se presenta un error durante el inicio de sesión.",
    "S18": "El usuario logra acceder correctamente a la plataforma.",
    "S19": "El usuario completa o actualiza la información de su perfil.",
    "S20": "El usuario carga o adjunta los documentos requeridos.",
    "S21": "Se detecta un error en los documentos cargados o faltan requisitos.",
    "S22": "El sistema realiza la validación de los datos y documentos del usuario.",
    "S23": "El usuario selecciona o ingresa a un programa específico.",
    "S24": "El usuario inicia el proceso de capacitación o formación.",
    "S25": "El usuario recibe acompañamiento o mentoría dentro del proceso.",
    "S26": "El usuario desarrolla una idea de negocio o proyecto emprendedor.",
    "S27": "El proyecto o desempeño del usuario entra en fase de evaluación.",
    "S28": "El usuario o proyecto no cumple los requisitos y es rechazado.",
    "S29": "El usuario o proyecto es aprobado satisfactoriamente.",
    "S30": "El usuario desarrolla o consolida un emprendimiento.",
    "S31": "El usuario obtiene una oportunidad laboral o empleo.",
    "S32": "El usuario abandona el proceso antes de finalizarlo.",
    "S33": "El usuario completa exitosamente todo el recorrido planteado."
}

estados_finales = ["S31", "S32", "S33"]
estado_exito = "S33"
estado_abandono = "S32"
estado_error = "S14"

# =====================================================
# FUNCIONES DEL MODELO
# =====================================================

def construir_matriz_conteos(recorridos, estados):
    matriz_conteos = pd.DataFrame(0, index=estados, columns=estados)
    for recorrido in recorridos:
        for i in range(len(recorrido) - 1):
            estado_actual = recorrido[i]
            estado_siguiente = recorrido[i + 1]
            if estado_actual in estados and estado_siguiente in estados:
                matriz_conteos.loc[estado_actual, estado_siguiente] += 1
    return matriz_conteos


def construir_matriz_probabilidades(matriz_conteos):
    matriz_probabilidades = matriz_conteos.div(
        matriz_conteos.sum(axis=1), axis=0
    ).fillna(0)
    return matriz_probabilidades


def simular_usuario(matriz_probabilidades, estado_inicial="S0", max_pasos=15):
    estado_actual = estado_inicial
    recorrido = [estado_actual]
    for _ in range(max_pasos):
        if estado_actual in estados_finales:
            break
        if estado_actual not in matriz_probabilidades.index:
            break
        probabilidades = matriz_probabilidades.loc[estado_actual]
        if probabilidades.sum() == 0:
            break
        siguiente_estado = np.random.choice(
            matriz_probabilidades.columns,
            p=probabilidades.values
        )
        recorrido.append(siguiente_estado)
        estado_actual = siguiente_estado
    return recorrido


def simular_varios_usuarios(n_usuarios, matriz_probabilidades, estado_inicial="S0", max_pasos=15):
    resultados = []
    for i in range(n_usuarios):
        recorrido = simular_usuario(
            matriz_probabilidades,
            estado_inicial=estado_inicial,
            max_pasos=max_pasos
        )
        estado_final = recorrido[-1]
        resultados.append({
            "Usuario": f"Usuario {i + 1}",
            "Recorrido": " → ".join(recorrido),
            "Recorrido traducido": " → ".join([nombres_estados.get(e, e) for e in recorrido]),
            "Estado final": estado_final,
            "Resultado": nombres_estados.get(estado_final, estado_final),
            "Número de pasos": len(recorrido)
        })
    return pd.DataFrame(resultados)


def identificar_resultado_mas_frecuente(df_resultados):
    if df_resultados.empty:
        return "Sin datos"
    return df_resultados["Resultado"].value_counts().idxmax()


def identificar_estado_critico_directo(matriz_probabilidades, estado_abandono="S32"):
    if estado_abandono not in matriz_probabilidades.columns:
        return None
    estados_a_excluir = estados_finales.copy()
    probabilidades_abandono = matriz_probabilidades[estado_abandono].drop(
        estados_a_excluir, errors="ignore"
    )
    if probabilidades_abandono.empty:
        return None
    estado_critico = probabilidades_abandono.idxmax()
    valor = probabilidades_abandono.max()
    return {"estado": estado_critico, "probabilidad": valor}


def identificar_estado_previo_al_abandono(df_resultados, estado_abandono="S32"):
    if df_resultados.empty:
        return None
    df_abandono = df_resultados[df_resultados["Estado final"] == estado_abandono].copy()
    if df_abandono.empty:
        return None
    estados_previos = []
    for recorrido in df_abandono["Recorrido"]:
        pasos = [p.strip() for p in recorrido.split("→")]
        if len(pasos) >= 2:
            estados_previos.append(pasos[-2])
    if len(estados_previos) == 0:
        return None
    serie_estados = pd.Series(estados_previos)
    estado_mas_critico = serie_estados.value_counts().idxmax()
    cantidad = serie_estados.value_counts().max()
    total_abandonos = len(df_abandono)
    total_usuarios = len(df_resultados)
    return {
        "estado": estado_mas_critico,
        "cantidad": cantidad,
        "total_abandonos": total_abandonos,
        "total_usuarios": total_usuarios,
        "porcentaje_sobre_abandonos": (cantidad / total_abandonos) * 100,
        "porcentaje_sobre_total": (cantidad / total_usuarios) * 100
    }


def generar_recomendacion(estado_critico, nombres_estados, descripciones_estados, matriz_probabilidades, estado_abandono="S32"):
    nombre_estado = nombres_estados.get(estado_critico, "Estado no identificado")
    descripcion_estado = descripciones_estados.get(estado_critico, "Sin descripción disponible")
    prob_abandono = 0
    if estado_critico in matriz_probabilidades.index and estado_abandono in matriz_probabilidades.columns:
        prob_abandono = matriz_probabilidades.loc[estado_critico, estado_abandono]
    texto_estado = f"{nombre_estado.lower()} {descripcion_estado.lower()}"
    if "registro" in texto_estado:
        causa = "Los usuarios podrían abandonar debido a formularios extensos, dificultades de acceso o falta de claridad en el proceso de inscripción."
        mejora = "Simplificar el registro, reducir campos obligatorios y permitir un acceso más rápido con validaciones claras."
        accion_matriz = "Reducir la transición hacia abandono o error de registro y aumentar la probabilidad de registro exitoso."
        indicador = "Tasa de registros completados."
    elif "documentos" in texto_estado:
        causa = "Los usuarios podrían abandonar por dificultades al subir documentos o desconocimiento de los requisitos."
        mejora = "Mostrar ejemplos claros, validar formatos automáticamente y permitir correcciones rápidas."
        accion_matriz = "Reducir transición hacia error documentos y aumentar validaciones exitosas."
        indicador = "Tasa de documentos aprobados."
    elif "login" in texto_estado or "acceso" in texto_estado:
        causa = "Los usuarios podrían tener problemas para ingresar debido a errores de autenticación o recuperación de acceso."
        mejora = "Implementar recuperación rápida de contraseña, mensajes claros de error y opciones de acceso simplificado."
        accion_matriz = "Reducir la probabilidad de error login y aumentar la transición hacia acceso exitoso."
        indicador = "Tasa de acceso exitoso."
    elif "programa" in texto_estado or "capacitacion" in texto_estado:
        causa = "El usuario podría no comprender claramente los beneficios o la continuidad del programa."
        mejora = "Agregar explicaciones visuales, rutas de aprendizaje y acompañamiento inicial."
        accion_matriz = "Reducir abandono durante capacitación y aumentar continuidad del proceso."
        indicador = "Tasa de permanencia en capacitación."
    elif "mentor" in texto_estado:
        causa = "El usuario podría sentirse desorientado o sin suficiente acompañamiento."
        mejora = "Fortalecer las mentorías, incluir seguimiento personalizado y sesiones de orientación."
        accion_matriz = "Aumentar transición hacia desarrollo de idea y reducir abandono."
        indicador = "Tasa de continuidad después de mentoría."
    elif "evaluacion" in texto_estado:
        causa = "La evaluación puede generar incertidumbre o percepción de dificultad."
        mejora = "Explicar criterios de evaluación, brindar retroalimentación y ejemplos de éxito."
        accion_matriz = "Reducir abandono previo a evaluación y aumentar aprobaciones."
        indicador = "Tasa de aprobación."
    elif "emprendimiento" in texto_estado:
        causa = "Los usuarios podrían necesitar más apoyo para consolidar sus proyectos."
        mejora = "Brindar asesoría empresarial, seguimiento financiero y conexiones estratégicas."
        accion_matriz = "Aumentar transición hacia éxito y sostenibilidad del emprendimiento."
        indicador = "Tasa de emprendimientos activos."
    elif "empleado" in texto_estado:
        causa = "El proceso de vinculación laboral puede no ser suficientemente claro o accesible."
        mejora = "Fortalecer alianzas empresariales y ofrecer orientación laboral personalizada."
        accion_matriz = "Incrementar transición hacia empleo exitoso."
        indicador = "Tasa de empleabilidad."
    else:
        causa = "El usuario podría estar encontrando fricción, poca claridad o demasiados pasos en el recorrido."
        mejora = "Optimizar la experiencia de usuario y agregar orientación más clara."
        accion_matriz = "Reducir abandono y aumentar transición hacia estados exitosos."
        indicador = "Tasa de avance del proceso."
    return {
        "estado": estado_critico,
        "nombre_estado": nombre_estado,
        "descripcion_estado": descripcion_estado,
        "prob_abandono": prob_abandono,
        "causa": causa,
        "mejora": mejora,
        "accion_matriz": accion_matriz,
        "indicador": indicador
    }


def construir_matriz_mejorada(matriz_probabilidades, estado_critico, estado_abandono="S32", reduccion_abandono=0.20):
    matriz_mejorada = matriz_probabilidades.copy()
    if estado_critico not in matriz_mejorada.index or estado_abandono not in matriz_mejorada.columns:
        return matriz_mejorada
    prob_actual_abandono = matriz_mejorada.loc[estado_critico, estado_abandono]
    reduccion_real = min(reduccion_abandono, prob_actual_abandono)
    if reduccion_real <= 0:
        return matriz_mejorada
    matriz_mejorada.loc[estado_critico, estado_abandono] = prob_actual_abandono - reduccion_real
    otras_transiciones = matriz_mejorada.loc[estado_critico].drop(estado_abandono)
    destinos_validos = otras_transiciones[otras_transiciones > 0].index.tolist()
    if len(destinos_validos) == 0:
        if estado_exito in matriz_mejorada.columns:
            matriz_mejorada.loc[estado_critico, estado_exito] += reduccion_real
    else:
        suma_destinos = matriz_mejorada.loc[estado_critico, destinos_validos].sum()
        for destino in destinos_validos:
            proporcion = matriz_mejorada.loc[estado_critico, destino] / suma_destinos
            matriz_mejorada.loc[estado_critico, destino] += reduccion_real * proporcion
    suma_fila = matriz_mejorada.loc[estado_critico].sum()
    if suma_fila > 0:
        matriz_mejorada.loc[estado_critico] = matriz_mejorada.loc[estado_critico] / suma_fila
    return matriz_mejorada


# =====================================================
# CONSTRUCCIÓN DE MATRICES Y TABLAS BASE
# =====================================================

matriz_conteos = construir_matriz_conteos(recorridos, estados)
matriz_probabilidades = construir_matriz_probabilidades(matriz_conteos)

df_estados = pd.DataFrame({
    "Código": estados,
    "Estado": [nombres_estados[e] for e in estados],
    "Descripción": [descripciones_estados[e] for e in estados],
    "Tipo": [
        "Inicial" if e == "S0" else
        "Final exitoso" if e == estado_exito else
        "Final negativo" if e in [estado_abandono, estado_error] else
        "Intermedio"
        for e in estados
    ]
})

df_recorridos = pd.DataFrame({
    "ID": [f"R{i + 1}" for i in range(len(recorridos))],
    "Recorrido codificado": [" → ".join(r) for r in recorridos],
    "Recorrido traducido": [" → ".join([nombres_estados.get(e, e) for e in r]) for r in recorridos],
    "Estado final": [r[-1] for r in recorridos],
    "Resultado": [nombres_estados.get(r[-1], r[-1]) for r in recorridos],
    "Número de pasos": [len(r) for r in recorridos]
})

# =====================================================
# INICIALIZAR session_state ANTES DE CUALQUIER TAB
# =====================================================
# FIX: Inicializar siempre en el arranque para evitar KeyError en tabs

if "df_resultados" not in st.session_state:
    st.session_state["df_resultados"] = simular_varios_usuarios(
        1000,
        matriz_probabilidades,
        estado_inicial="S0",
        max_pasos=34
    )

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("Colombia Comparte Analytics")
st.sidebar.caption("Simulación de navegación de usuarios con cadenas de Márkov.")

n_usuarios = st.sidebar.slider(
    "Usuarios a simular",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

estado_inicial = st.sidebar.selectbox(
    "Estado inicial",
    options=estados,
    index=0,
    format_func=lambda x: f"{x} - {nombres_estados.get(x, x)}"
)

max_pasos = st.sidebar.slider(
    "Máximo de pasos por usuario",
    min_value=5,
    max_value=34,
    value=34,
    step=1
)

st.sidebar.markdown("---")
st.sidebar.subheader("Estados finales")
st.sidebar.write(f"{estado_exito}: {nombres_estados.get(estado_exito, estado_exito)}")
st.sidebar.write(f"{estado_abandono}: {nombres_estados.get(estado_abandono, estado_abandono)}")
st.sidebar.write(f"{estado_error}: {nombres_estados.get(estado_error, estado_error)}")

st.sidebar.markdown("---")
st.sidebar.caption("Cambie la cantidad de usuarios, el estado inicial y el máximo de pasos antes de ejecutar la simulación.")

# =====================================================
# ENCABEZADO
# =====================================================

st.markdown("""
<div class="hero">
    <h1>Colombia comparte Analytics</h1>
    <p>
        Dashboard ejecutivo para modelar recorridos de usuario, simular comportamiento con cadenas de Márkov
        y generar recomendaciones de mejora basadas en abandono.
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# MÉTRICAS SUPERIORES — usar df de session_state
# =====================================================

df_resultados = st.session_state["df_resultados"]
resultado_mas_frecuente = identificar_resultado_mas_frecuente(df_resultados)
diagnostico_directo = identificar_estado_critico_directo(matriz_probabilidades, estado_abandono=estado_abandono)
diagnostico_previo = identificar_estado_previo_al_abandono(df_resultados, estado_abandono=estado_abandono)

if diagnostico_previo is not None:
    estado_critico_dashboard = diagnostico_previo["estado"]
elif diagnostico_directo is not None:
    estado_critico_dashboard = diagnostico_directo["estado"]
else:
    estado_critico_dashboard = "No definido"

promedio_pasos = df_resultados["Número de pasos"].mean()

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="label">Estados definidos</div>
        <div class="value">{len(estados)}</div>
        <div class="detail">Puntos posibles dentro del recorrido.</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="label">Recorridos base</div>
        <div class="value">{len(recorridos)}</div>
        <div class="detail">Datos usados para construir la matriz.</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="label">Usuarios simulados</div>
        <div class="value">{len(df_resultados)}</div>
        <div class="detail">Muestra generada por el modelo.</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="label">Resultado frecuente</div>
        <div class="value" style="font-size:20px;">{resultado_mas_frecuente}</div>
        <div class="detail">Resultado dominante en la simulación.</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="metric-card">
        <div class="label">Estado crítico</div>
        <div class="value" style="font-size:20px;">{estado_critico_dashboard}</div>
        <div class="detail">Punto más asociado al abandono.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# PESTAÑAS
# =====================================================

tab_resumen, tab_estados, tab_recorridos, tab_matriz, tab_simulacion, tab_resultados, tab_recomendacion = st.tabs([
    "Resumen ejecutivo",
    "Estados",
    "Recorridos",
    "Matriz de transición",
    "Simulación",
    "Resultados",
    "Diagnóstico y mejora"
])

# =====================================================
# TAB RESUMEN
# =====================================================

with tab_resumen:
    st.markdown('<div class="section-title">Resumen ejecutivo del modelo</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Esta vista presenta la lógica general del simulador y la utilidad del modelo para apoyar decisiones de mejora en una plataforma digital.</div>',
        unsafe_allow_html=True
    )

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.markdown("""
        <div class="status-success">
            <b>Resultado exitoso</b><br><br>
            El usuario completa el proceso y alcanza el objetivo definido por el sistema.
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="status-warning">
            <b>Abandono</b><br><br>
            El usuario sale antes de terminar el recorrido esperado.
        </div>
        """, unsafe_allow_html=True)

    with col_c:
        st.markdown("""
        <div class="status-danger">
            <b>Error o bloqueo</b><br><br>
            El usuario encuentra una falla, barrera técnica o dificultad que impide avanzar.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="panel-dark">
        <h3>Flujo analítico del simulador</h3>
        <p>
        El sistema parte de recorridos observados o simulados, calcula transiciones entre estados,
        construye una matriz de probabilidades, simula nuevos usuarios e identifica oportunidades de mejora.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""<div class="step-box"><div class="step-number">Paso 1</div><div class="step-title">Modelar recorridos</div><div class="step-text">Se definen estados y caminos realistas de usuario.</div></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="step-box"><div class="step-number">Paso 2</div><div class="step-title">Calcular matriz</div><div class="step-text">Se transforman transiciones observadas en probabilidades.</div></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="step-box"><div class="step-number">Paso 3</div><div class="step-title">Simular usuarios</div><div class="step-text">Se ejecutan múltiples recorridos posibles bajo el modelo.</div></div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""<div class="step-box"><div class="step-number">Paso 4</div><div class="step-title">Recomendar mejora</div><div class="step-text">Se detecta el abandono crítico y se propone una acción.</div></div>""", unsafe_allow_html=True)

# =====================================================
# TAB ESTADOS
# =====================================================

with tab_estados:
    st.markdown('<div class="section-title">Estados del modelo</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Cada estado representa un momento relevante del recorrido del usuario. Estos estados son la base de la cadena de Márkov.</div>',
        unsafe_allow_html=True
    )
    filtro_tipo = st.multiselect(
        "Filtrar por tipo de estado",
        options=df_estados["Tipo"].unique(),
        default=df_estados["Tipo"].unique()
    )
    df_filtrado = df_estados[df_estados["Tipo"].isin(filtro_tipo)]
    st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

# =====================================================
# TAB RECORRIDOS
# =====================================================

with tab_recorridos:
    st.markdown('<div class="section-title">Recorridos base de usuarios</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Los recorridos permiten observar cómo se desplaza un usuario entre estados. A partir de estos caminos se construye la matriz de transición.</div>',
        unsafe_allow_html=True
    )
    resultado_filtro = st.multiselect(
        "Filtrar por resultado final",
        options=df_recorridos["Resultado"].unique(),
        default=df_recorridos["Resultado"].unique()
    )
    df_recorridos_filtrado = df_recorridos[df_recorridos["Resultado"].isin(resultado_filtro)]
    st.dataframe(df_recorridos_filtrado, use_container_width=True, hide_index=True)

    st.markdown('<div class="section-title" style="font-size:22px;">Lectura de un recorrido</div>', unsafe_allow_html=True)
    recorrido_elegido = st.selectbox("Seleccione un recorrido para analizarlo", options=df_recorridos["ID"])
    fila = df_recorridos[df_recorridos["ID"] == recorrido_elegido].iloc[0]
    col_ruta1, col_ruta2 = st.columns(2)
    with col_ruta1:
        st.info(f"Recorrido codificado: {fila['Recorrido codificado']}")
    with col_ruta2:
        st.success(f"Recorrido traducido: {fila['Recorrido traducido']}")

# =====================================================
# TAB MATRIZ
# =====================================================

with tab_matriz:
    st.markdown('<div class="section-title">Matriz de transición</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">La matriz de transición indica la probabilidad de pasar de un estado a otro. Es el núcleo matemático del modelo de cadenas de Márkov.</div>',
        unsafe_allow_html=True
    )
    opcion_matriz = st.radio(
        "Seleccione la matriz que desea visualizar",
        ["Matriz de conteos", "Matriz de probabilidades"],
        horizontal=True
    )
    if opcion_matriz == "Matriz de conteos":
        st.dataframe(matriz_conteos, use_container_width=True)
    else:
        st.dataframe(matriz_probabilidades.round(3), use_container_width=True)

    st.markdown('<div class="section-title" style="font-size:22px;">Diagnóstico directo desde la matriz</div>', unsafe_allow_html=True)
    if diagnostico_directo is not None:
        estado_critico_directo = diagnostico_directo["estado"]
        prob_critica = diagnostico_directo["probabilidad"]
        st.warning(
            f"El estado con mayor probabilidad directa de abandono es "
            f"{estado_critico_directo} - {nombres_estados.get(estado_critico_directo, estado_critico_directo)}, "
            f"con una probabilidad de abandono de {prob_critica:.2%}."
        )
    else:
        st.info("No se detectó un estado crítico claro desde la matriz.")

# =====================================================
# TAB SIMULACIÓN — FIX: reemplazar st.metric con HTML
# =====================================================

with tab_simulacion:
    st.markdown('<div class="section-title">Simulación de usuarios</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Ejecute el modelo para generar recorridos de nuevos usuarios. Cada usuario avanza según las probabilidades de la matriz.</div>',
        unsafe_allow_html=True
    )

    col_sim1, col_sim2 = st.columns([1, 2])

    with col_sim1:
        # FIX: Usar HTML personalizado en lugar de st.metric (evita conflicto con CSS global)
        st.markdown(f"""
        <div class="sim-info-card">
            <div class="sim-label">Usuarios configurados</div>
            <div class="sim-value">{n_usuarios:,}</div>
        </div>
        <div class="sim-info-card">
            <div class="sim-label">Estado inicial</div>
            <div class="sim-value" style="font-size:18px;">{estado_inicial} — {nombres_estados.get(estado_inicial, estado_inicial)}</div>
        </div>
        <div class="sim-info-card">
            <div class="sim-label">Máximo de pasos</div>
            <div class="sim-value">{max_pasos}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # FIX: Eliminar width="stretch" — el botón ya es 100% por CSS
        if st.button("▶ Ejecutar simulación"):
            st.session_state["df_resultados"] = simular_varios_usuarios(
                n_usuarios,
                matriz_probabilidades,
                estado_inicial=estado_inicial,
                max_pasos=max_pasos
            )
            if "df_resultados_mejorado" in st.session_state:
                del st.session_state["df_resultados_mejorado"]
            if "recomendacion" in st.session_state:
                del st.session_state["recomendacion"]
            st.success("✅ Simulación ejecutada correctamente.")

    with col_sim2:
        st.markdown('<div class="section-title" style="font-size:22px;">Vista previa de usuarios simulados</div>', unsafe_allow_html=True)
        st.dataframe(
            st.session_state["df_resultados"].head(15),
            use_container_width=True,
            hide_index=True
        )

# =====================================================
# TAB RESULTADOS — FIX: leer siempre de session_state
# =====================================================

with tab_resultados:
    st.markdown('<div class="section-title">Resultados de la simulación</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Los resultados permiten observar tendencias generales del sistema: éxito, abandono, error y rutas más frecuentes.</div>',
        unsafe_allow_html=True
    )

    # FIX: Siempre leer de session_state (garantizado que existe)
    df_resultados_tab = st.session_state["df_resultados"]

    conteo_resultados = df_resultados_tab["Resultado"].value_counts()
    porcentajes = df_resultados_tab["Resultado"].value_counts(normalize=True) * 100

    nombre_exito = nombres_estados.get(estado_exito, estado_exito)
    nombre_abandono = nombres_estados.get(estado_abandono, estado_abandono)
    nombre_error = nombres_estados.get(estado_error, estado_error)

    exito = porcentajes.get(nombre_exito, 0)
    abandono = porcentajes.get(nombre_abandono, 0)
    error = porcentajes.get(nombre_error, 0)
    promedio_pasos_tab = df_resultados_tab["Número de pasos"].mean()

    # FIX: Usar HTML en lugar de st.metric para evitar cajas vacías
    col_r1, col_r2, col_r3, col_r4 = st.columns(4)
    with col_r1:
        st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Éxito</div><div class="sim-value" style="color:#166534;">{exito:.1f}%</div></div>""", unsafe_allow_html=True)
    with col_r2:
        st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Abandono</div><div class="sim-value" style="color:#92400e;">{abandono:.1f}%</div></div>""", unsafe_allow_html=True)
    with col_r3:
        st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Error</div><div class="sim-value" style="color:#991b1b;">{error:.1f}%</div></div>""", unsafe_allow_html=True)
    with col_r4:
        st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Promedio de pasos</div><div class="sim-value">{promedio_pasos_tab:.1f}</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_tabla, col_grafica = st.columns([1, 1])

    with col_tabla:
        st.markdown('<div class="section-title" style="font-size:22px;">Tabla resumen</div>', unsafe_allow_html=True)
        df_resumen = pd.DataFrame({
            "Cantidad": conteo_resultados,
            "Porcentaje (%)": porcentajes.round(2)
        })
        st.dataframe(df_resumen, use_container_width=True)

    with col_grafica:
        st.markdown('<div class="section-title" style="font-size:22px;">Distribución de resultados</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(8, 5))
        conteo_resultados.plot(kind="bar", ax=ax, color="#1d4ed8")
        ax.set_title("Resultados finales de usuarios simulados")
        ax.set_xlabel("Resultado final")
        ax.set_ylabel("Cantidad de usuarios")
        ax.tick_params(axis="x", rotation=30)
        st.pyplot(fig)
        plt.close(fig)

    st.markdown('<div class="section-title" style="font-size:22px;">Recorridos más frecuentes</div>', unsafe_allow_html=True)
    rutas_frecuentes = df_resultados_tab["Recorrido"].value_counts().head(5)
    df_rutas = rutas_frecuentes.reset_index()
    df_rutas.columns = ["Recorrido", "Frecuencia"]
    st.dataframe(df_rutas, use_container_width=True, hide_index=True)

# =====================================================
# TAB DIAGNÓSTICO Y MEJORA — FIX: leer de session_state
# =====================================================

with tab_recomendacion:
    st.markdown('<div class="section-title">Diagnóstico y mejora del abandono</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Esta sección convierte la simulación en una herramienta de decisión: identifica el estado más asociado al abandono y genera una recomendación de mejora.</div>',
        unsafe_allow_html=True
    )

    # FIX: Siempre leer de session_state
    df_resultados_diag = st.session_state["df_resultados"]

    diagnostico_abandono = identificar_estado_previo_al_abandono(
        df_resultados_diag,
        estado_abandono=estado_abandono
    )

    if diagnostico_abandono is None:
        st.success("No se detectaron abandonos en la simulación actual.")
        st.write("Esto puede indicar que el flujo tiene una alta probabilidad de éxito o que el estado de abandono no está configurado correctamente.")
    else:
        estado_abandono_critico = diagnostico_abandono["estado"]
        nombre_estado_critico = nombres_estados.get(estado_abandono_critico, "Estado no identificado")
        descripcion_estado_critico = descripciones_estados.get(estado_abandono_critico, "Sin descripción disponible")

        # FIX: Usar HTML en lugar de st.metric
        col_a, col_b, col_c, col_d = st.columns(4)
        with col_a:
            st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Estado crítico</div><div class="sim-value">{estado_abandono_critico}</div></div>""", unsafe_allow_html=True)
        with col_b:
            st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Nombre del estado</div><div class="sim-value" style="font-size:16px;">{nombre_estado_critico}</div></div>""", unsafe_allow_html=True)
        with col_c:
            st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Abandonos asociados</div><div class="sim-value" style="color:#991b1b;">{diagnostico_abandono['cantidad']}</div></div>""", unsafe_allow_html=True)
        with col_d:
            st.markdown(f"""<div class="sim-info-card"><div class="sim-label">Participación en abandonos</div><div class="sim-value" style="color:#92400e;">{diagnostico_abandono['porcentaje_sobre_abandonos']:.1f}%</div></div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="diagnostic">
            <b>Diagnóstico principal</b><br><br>
            El estado más crítico antes del abandono es <b>{estado_abandono_critico} - {nombre_estado_critico}</b>.<br>
            <b>Descripción:</b> {descripcion_estado_critico}<br><br>
            De todos los usuarios que abandonaron, el <b>{diagnostico_abandono['porcentaje_sobre_abandonos']:.1f}%</b>
            lo hizo después de pasar por este estado. Esto lo convierte en un punto prioritario para revisar y mejorar.
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-title" style="font-size:22px;">Recomendación de mejora</div>', unsafe_allow_html=True)
        st.write("Presione el botón para generar una recomendación basada en el estado crítico detectado por la simulación.")

        # FIX: Eliminar width="stretch"
        if st.button("Generar recomendación ejecutiva"):
            recomendacion = generar_recomendacion(
                estado_abandono_critico,
                nombres_estados,
                descripciones_estados,
                matriz_probabilidades,
                estado_abandono=estado_abandono
            )
            st.session_state["recomendacion"] = recomendacion

        if "recomendacion" in st.session_state:
            recomendacion = st.session_state["recomendacion"]
            st.markdown(f"""
            <div class="recommendation">
                <h3>Propuesta de intervención</h3>
                <b>Estado analizado:</b> {recomendacion["estado"]} - {recomendacion["nombre_estado"]}<br>
                <b>Probabilidad directa de abandono desde este estado:</b> {recomendacion["prob_abandono"]:.2%}<br><br>
                <b>Posible causa:</b><br>{recomendacion["causa"]}<br><br>
                <b>Mejora recomendada:</b><br>{recomendacion["mejora"]}<br><br>
                <b>Ajuste sugerido en la matriz:</b><br>{recomendacion["accion_matriz"]}<br><br>
                <b>Indicador de validación:</b><br>{recomendacion["indicador"]}
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="section-title" style="font-size:22px;">Evaluación de escenario mejorado</div>', unsafe_allow_html=True)
        st.write("Reduzca la probabilidad de abandono desde el estado crítico y ejecute una nueva simulación para comparar el escenario inicial contra el mejorado.")

        reduccion = st.slider(
            "Reducción de probabilidad de abandono desde el estado crítico",
            min_value=0.05,
            max_value=0.50,
            value=0.20,
            step=0.05
        )

        # FIX: Eliminar width="stretch"
        if st.button("Simular escenario mejorado"):
            matriz_mejorada = construir_matriz_mejorada(
                matriz_probabilidades,
                estado_abandono_critico,
                estado_abandono=estado_abandono,
                reduccion_abandono=reduccion
            )
            df_resultados_mejorado = simular_varios_usuarios(
                n_usuarios,
                matriz_mejorada,
                estado_inicial=estado_inicial,
                max_pasos=max_pasos
            )
            st.session_state["matriz_mejorada"] = matriz_mejorada
            st.session_state["df_resultados_mejorado"] = df_resultados_mejorado
            st.success("✅ Escenario mejorado simulado correctamente.")

        if "df_resultados_mejorado" in st.session_state:
            st.markdown('<div class="section-title" style="font-size:22px;">Comparación de escenarios</div>', unsafe_allow_html=True)

            df_mejorado = st.session_state["df_resultados_mejorado"]
            porcentajes_inicial = df_resultados_diag["Resultado"].value_counts(normalize=True) * 100
            porcentajes_mejorado = df_mejorado["Resultado"].value_counts(normalize=True) * 100
            resultados_posibles = sorted(
                list(set(porcentajes_inicial.index).union(set(porcentajes_mejorado.index)))
            )
            df_comparacion = pd.DataFrame({
                "Resultado": resultados_posibles,
                "Escenario inicial (%)": [porcentajes_inicial.get(r, 0) for r in resultados_posibles],
                "Escenario mejorado (%)": [porcentajes_mejorado.get(r, 0) for r in resultados_posibles],
            })
            df_comparacion["Cambio (%)"] = (
                df_comparacion["Escenario mejorado (%)"] - df_comparacion["Escenario inicial (%)"]
            )
            st.dataframe(df_comparacion.round(2), use_container_width=True, hide_index=True)

            fig2, ax2 = plt.subplots(figsize=(9, 5))
            df_comparacion.set_index("Resultado")[["Escenario inicial (%)", "Escenario mejorado (%)"]].plot(
                kind="bar", ax=ax2
            )
            ax2.set_title("Comparación de resultados: escenario inicial vs escenario mejorado")
            ax2.set_xlabel("Resultado final")
            ax2.set_ylabel("Porcentaje")
            ax2.tick_params(axis="x", rotation=30)
            st.pyplot(fig2)
            plt.close(fig2)

            st.info("Esta comparación permite justificar si la mejora propuesta realmente reduce el abandono o aumenta el éxito dentro del modelo simulado.")