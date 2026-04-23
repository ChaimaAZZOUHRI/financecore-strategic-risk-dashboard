import pandas as pd
import streamlit as st


def format_currency(value: float) -> str:
    if pd.isna(value):
        return "0.00 €"
    return f"{value:,.2f} €".replace(",", " ")


def format_integer(value) -> str:
    try:
        return f"{int(value):,}".replace(",", " ")
    except Exception:
        return str(value)


def safe_divide(a, b):
    return a / b if b not in (0, None) else 0


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8")


def style_risk_dataframe(df: pd.DataFrame):
    def color_risk(val):
        val = str(val).lower()
        if "🟣" in val or "high" in val or "élevé" in val or "eleve" in val:
            return "color: #762a83; font-weight: 700;"
        if "🟢" in val or "low" in val or "faible" in val or "moyen" in val or "medium" in val:
            return "color: #1b7837; font-weight: 700;"
        return "color: #374151;"

    styler = df.style
    if "Risk level" in df.columns:
        styler = styler.map(color_risk, subset=["Risk level"])
    return styler


def apply_global_style():
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(180deg, #f7f7fb 0%, #f3f4f8 100%);
    color: #1f2937;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1250px;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f5f7f6 0%, #eef2ef 100%);
    border-right: 1px solid #dde3dd;
}

section[data-testid="stSidebar"] .stRadio label,
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMultiSelect label,
section[data-testid="stSidebar"] .stSlider label {
    font-weight: 600;
    color: #2b2b2b;
}

.fc-page-title {
    font-size: 2.5rem;
    font-weight: 800;
    color: #1f2937;
    margin-bottom: 0.4rem;
    line-height: 1.1;
}

.fc-page-subtitle {
    font-size: 1.1rem;
    color: #5b6472;
    margin-bottom: 1.5rem;
}

.fc-hero {
    background: linear-gradient(135deg, #f3eef7 0%, #eef7f1 100%);
    border: 1px solid #e3dbe8;
    border-radius: 20px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 8px 24px rgba(31, 41, 55, 0.06);
}

.fc-hero-title {
    font-size: 2.2rem;
    font-weight: 800;
    color: #20263a;
    margin-bottom: 0.4rem;
}

.fc-hero-text {
    font-size: 1.03rem;
    color: #556070;
    margin-bottom: 0.8rem;
}

.fc-badge-wrap {
    display: flex;
    gap: 0.8rem;
    flex-wrap: wrap;
    margin-top: 0.4rem;
}

.fc-badge {
    display: inline-block;
    padding: 0.55rem 0.9rem;
    border-radius: 999px;
    font-size: 0.92rem;
    font-weight: 600;
    border: 1px solid transparent;
}

.fc-badge-success {
    background: #e8f5ee;
    color: #1d6b47;
    border-color: #b8dfc8;
}

.fc-badge-info {
    background: #f1eef8;
    color: #6a3ea1;
    border-color: #daccee;
}

.fc-card {
    background: #ffffff;
    border: 1px solid #e6e8ef;
    border-radius: 18px;
    padding: 1.3rem 1.2rem;
    box-shadow: 0 6px 18px rgba(31, 41, 55, 0.05);
    height: 100%;
}

.fc-card h3 {
    margin-top: 0;
    margin-bottom: 0.7rem;
    color: #222c3c;
    font-size: 1.4rem;
    font-weight: 750;
}

.fc-card p {
    color: #5e6775;
    font-size: 0.98rem;
    margin-bottom: 0.7rem;
}

.fc-card ul {
    padding-left: 1.2rem;
    margin-bottom: 0;
}

.fc-card li {
    margin-bottom: 0.45rem;
    color: #384252;
}

.fc-mini-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
}

.fc-mini-metric {
    background: white;
    border: 1px solid #e5e7ef;
    border-radius: 16px;
    padding: 1rem 1rem;
    box-shadow: 0 4px 14px rgba(31, 41, 55, 0.04);
}

.fc-mini-label {
    font-size: 0.88rem;
    color: #6b7280;
    margin-bottom: 0.3rem;
}

.fc-mini-value {
    font-size: 1.45rem;
    font-weight: 800;
    color: #222c3c;
}

.fc-section-title {
    font-size: 1.35rem;
    font-weight: 750;
    color: #263041;
    margin-top: 0.2rem;
    margin-bottom: 1rem;
}

div[data-testid="metric-container"] {
    background: white;
    border: 1px solid #e5e7ef;
    padding: 1rem;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(31, 41, 55, 0.04);
}

footer {
    visibility: hidden;
}
</style>
        """,
        unsafe_allow_html=True,
    )