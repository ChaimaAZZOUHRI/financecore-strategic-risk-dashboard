import streamlit as st

from src.database import load_dashboard_base
from src.filters import render_sidebar_filters, apply_filters
from src.kpis import (
    compute_rejection_rate,
    compute_average_credit_score,
    compute_total_anomalies,
    compute_total_transactions,
)
from src.charts import (
    build_risk_heatmap,
    build_risk_scatter,
    build_top_risk_clients_table,
)
from src.logger import setup_logger
from src.utils import (
    apply_global_style,
    format_integer,
    dataframe_to_csv_bytes,
    style_risk_dataframe,
)

logger = setup_logger(__name__)

apply_global_style()

st.markdown(
    '<div class="fc-page-title">Risk Analysis</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="fc-page-subtitle">Credit risk monitoring, rejection analysis, anomaly detection, and identification of the highest-risk clients.</div>',
    unsafe_allow_html=True,
)

try:
    df = load_dashboard_base()
    logger.info("Risk Analysis: vw_dashboard_base loaded successfully.")
except Exception as exc:
    st.error("Unable to load dashboard data from vw_dashboard_base.")
    logger.error("Risk Analysis loading error: %s", exc, exc_info=True)
    st.stop()

filters = render_sidebar_filters(df)

df_filtered = apply_filters(
    df=df,
    selected_agences=filters["agences"],
    selected_segments=filters["segments"],
    selected_produits=filters["produits"],
    selected_years=filters["years"],
)

if df_filtered.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

period_min = (
    df_filtered["date_transaction"].min().strftime("%Y-%m-%d")
    if "date_transaction" in df_filtered.columns and not df_filtered["date_transaction"].isna().all()
    else "N/A"
)
period_max = (
    df_filtered["date_transaction"].max().strftime("%Y-%m-%d")
    if "date_transaction" in df_filtered.columns and not df_filtered["date_transaction"].isna().all()
    else "N/A"
)

st.caption(
    f"Active period: **{period_min}** to **{period_max}** | "
    f"Transactions analyzed: **{format_integer(len(df_filtered))}**"
)

rejection_rate = compute_rejection_rate(df_filtered)
average_credit_score = compute_average_credit_score(df_filtered)
total_anomalies = compute_total_anomalies(df_filtered)
total_transactions = compute_total_transactions(df_filtered)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("Rejection rate", f"{rejection_rate:.2f}%")

with kpi2:
    st.metric("Average credit score", f"{average_credit_score:.2f}")

with kpi3:
    st.metric("Anomalies detected", format_integer(total_anomalies))

with kpi4:
    st.metric("Transactions analyzed", format_integer(total_transactions))

st.markdown("")

risk_note_col1, risk_note_col2 = st.columns(2)
with risk_note_col1:
    st.caption(
        "The rejection rate is computed from the derived `is_rejected` field available in `vw_dashboard_base`."
    )
with risk_note_col2:
    st.caption(
        "The anomaly count is based on the `is_anomaly` flag loaded from the transaction model."
    )

st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### Correlation heatmap")
    fig_heatmap = build_risk_heatmap(df_filtered)
    st.plotly_chart(fig_heatmap, use_container_width=True)

with col_right:
    st.markdown("### Credit score vs transaction amount")
    fig_scatter = build_risk_scatter(df_filtered)
    st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("---")

st.markdown("### Top 10 clients at risk")

top_risk_df = build_top_risk_clients_table(df_filtered, limit=10).copy()

def risk_badge(value: str) -> str:
    if not isinstance(value, str):
        return "⚪ Unknown"
    v = value.strip().lower()
    if v in {"eleve", "élevé", "high", "risque"}:
        return f"🟣 {value}"
    if v in {"moyen", "medium", "modere", "modéré"}:
        return f"🟢 {value}"
    if v in {"faible", "low"}:
        return f"🟢 {value}"
    return f"⚪ {value}"

if not top_risk_df.empty:
    top_risk_df["risk_label"] = top_risk_df["risque_nom"].apply(risk_badge)
    top_risk_df["score_credit_moyen"] = top_risk_df["score_credit_moyen"].round(2)
    top_risk_df["volume_total_eur"] = top_risk_df["volume_total_eur"].round(2)

    top_risk_display = top_risk_df[
        [
            "client_id",
            "segment_nom",
            "risk_label",
            "score_credit_moyen",
            "nb_transactions",
            "nb_rejets",
            "nb_anomalies",
            "volume_total_eur",
        ]
    ].rename(
        columns={
            "client_id": "Client ID",
            "segment_nom": "Segment",
            "risk_label": "Risk level",
            "score_credit_moyen": "Avg credit score",
            "nb_transactions": "Transactions",
            "nb_rejets": "Rejections",
            "nb_anomalies": "Anomalies",
            "volume_total_eur": "Total volume (€)",
        }
    )

    st.dataframe(
        style_risk_dataframe(top_risk_display),
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("No high-risk client summary is available for the selected filters.")

st.markdown("")

st.markdown("### Risk category summary")

risk_summary = (
    df_filtered.groupby("risque_nom", as_index=False)
    .agg(
        transactions=("transaction_id", "count"),
        avg_credit_score=("score_credit_client", "mean"),
        rejections=("is_rejected", "sum"),
        anomalies=("is_anomaly", "sum"),
        total_volume_eur=("montant_eur", lambda s: s.abs().sum()),
    )
    .sort_values("rejections", ascending=False)
)

if not risk_summary.empty:
    risk_summary["avg_credit_score"] = risk_summary["avg_credit_score"].round(2)
    risk_summary["total_volume_eur"] = risk_summary["total_volume_eur"].round(2)

    st.dataframe(
        risk_summary.rename(
            columns={
                "risque_nom": "Risk category",
                "transactions": "Transactions",
                "avg_credit_score": "Avg credit score",
                "rejections": "Rejections",
                "anomalies": "Anomalies",
                "total_volume_eur": "Total volume (€)",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

st.markdown("")

st.download_button(
    label="Download filtered risk data (CSV)",
    data=dataframe_to_csv_bytes(df_filtered),
    file_name="financecore_risk_filtered_data.csv",
    mime="text/csv",
)

logger.info("Risk Analysis page rendered successfully.")