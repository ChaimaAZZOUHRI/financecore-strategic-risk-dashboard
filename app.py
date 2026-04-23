import streamlit as st

from src.database import load_dashboard_base, test_connection
from src.logger import setup_logger
from src.utils import apply_global_style, format_integer

logger = setup_logger(__name__)

st.set_page_config(
    page_title="FinanceCore Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_global_style()

connection_ok = test_connection()

if connection_ok:
    try:
        df = load_dashboard_base()
        n_rows = len(df)
        n_clients = df["client_id"].nunique() if "client_id" in df.columns else 0
        n_agences = df["agence_nom"].nunique() if "agence_nom" in df.columns else 0
        logger.info("Application home loaded successfully.")
    except Exception as exc:
        st.error("Connected to PostgreSQL, but failed to load the dashboard dataset.")
        logger.error("Error while loading dashboard base in app.py: %s", exc, exc_info=True)
        st.stop()
else:
    st.error("Unable to connect to PostgreSQL. Please check your database configuration.")
    logger.error("Database connection failed in app.py.")
    st.stop()

st.markdown(
    f"""<div class="fc-hero">
<div class="fc-hero-title">FinanceCore SA Dashboard</div>
<div class="fc-hero-text">
Strategic monitoring and risk analytics powered by PostgreSQL and Streamlit.
This dashboard centralizes business KPIs, operational performance, and credit-risk insights
into one clean decision-support interface.
</div>
<div class="fc-badge-wrap">
<span class="fc-badge fc-badge-success">● PostgreSQL connection active</span>
<span class="fc-badge fc-badge-info">● {format_integer(n_rows)} rows loaded</span>
</div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown(
    f"""<div class="fc-mini-grid">
<div class="fc-mini-metric">
<div class="fc-mini-label">Loaded rows</div>
<div class="fc-mini-value">{format_integer(n_rows)}</div>
</div>
<div class="fc-mini-metric">
<div class="fc-mini-label">Distinct clients</div>
<div class="fc-mini-value">{format_integer(n_clients)}</div>
</div>
<div class="fc-mini-metric">
<div class="fc-mini-label">Covered agencies</div>
<div class="fc-mini-value">{format_integer(n_agences)}</div>
</div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown('<div class="fc-section-title">Dashboard modules</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown(
        """<div class="fc-card">
<h3>Executive View</h3>
<p>A clear business overview for strategic monitoring of banking performance.</p>
<ul>
<li>Track key business KPIs</li>
<li>Monitor monthly credits and debits</li>
<li>Compare agencies and products</li>
<li>Explore client segment distribution</li>
</ul>
</div>""",
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """<div class="fc-card">
<h3>Risk Analysis</h3>
<p>A focused analytical view for credit-risk behavior, anomalies, and rejected operations.</p>
<ul>
<li>Analyze rejection rate and anomaly count</li>
<li>Visualize credit score behavior</li>
<li>Identify the most at-risk clients</li>
<li>Export filtered datasets for reporting</li>
</ul>
</div>""",
        unsafe_allow_html=True,
    )

st.info("Use the navigation menu on the left to open the Executive View and Risk Analysis pages.")