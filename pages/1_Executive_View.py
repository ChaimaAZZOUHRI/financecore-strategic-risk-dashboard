import streamlit as st

from src.database import load_dashboard_base
from src.filters import render_sidebar_filters, apply_filters
from src.kpis import (
    compute_total_transactions,
    compute_total_volume_eur,
    compute_active_clients,
    compute_average_ticket_eur,
    compute_total_credits_eur,
    compute_total_debits_eur,
    compute_net_flow_eur,
    compute_rejection_rate,
)
from src.charts import (
    build_monthly_credit_debit_chart,
    build_agency_bar_chart,
    build_product_bar_chart,
    build_segment_pie_chart,
)
from src.logger import setup_logger
from src.utils import (
    apply_global_style,
    format_currency,
    format_integer,
    dataframe_to_csv_bytes,
)

logger = setup_logger(__name__)

apply_global_style()

st.markdown('<div class="fc-page-title">Executive View</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="fc-page-subtitle">Executive monitoring of transaction activity, product performance, and customer segmentation.</div>',
    unsafe_allow_html=True,
)

try:
    df = load_dashboard_base()
    logger.info("Executive View: vw_dashboard_base loaded successfully.")
except Exception as exc:
    st.error("Unable to load dashboard data from vw_dashboard_base.")
    logger.error("Executive View loading error: %s", exc, exc_info=True)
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

top_agency_df = (
    df_filtered.groupby("agence_nom", as_index=False)["montant_eur"]
    .apply(lambda s: s.abs().sum())
    .sort_values("montant_eur", ascending=False)
)

top_product_df = (
    df_filtered.groupby("produit_nom", as_index=False)["montant_eur"]
    .apply(lambda s: s.abs().sum())
    .sort_values("montant_eur", ascending=False)
)

top_agency = top_agency_df.iloc[0]["agence_nom"] if not top_agency_df.empty else "N/A"
top_product = top_product_df.iloc[0]["produit_nom"] if not top_product_df.empty else "N/A"

st.caption(
    f"Active period: **{period_min}** to **{period_max}** | "
    f"Top agency: **{top_agency}** | "
    f"Top product: **{top_product}**"
)

total_transactions = compute_total_transactions(df_filtered)
total_volume_eur = compute_total_volume_eur(df_filtered)
active_clients = compute_active_clients(df_filtered)
average_ticket_eur = compute_average_ticket_eur(df_filtered)

total_credits_eur = compute_total_credits_eur(df_filtered)
total_debits_eur = compute_total_debits_eur(df_filtered)
net_flow_eur = compute_net_flow_eur(df_filtered)
rejection_rate = compute_rejection_rate(df_filtered)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("Total transactions", format_integer(total_transactions))

with kpi2:
    st.metric("Total financial volume", format_currency(total_volume_eur))

with kpi3:
    st.metric("Active clients", format_integer(active_clients))

with kpi4:
    st.metric("Average ticket", format_currency(average_ticket_eur))

st.markdown("")

info1, info2, info3, info4 = st.columns(4)

with info1:
    st.caption(f"Credits: {format_currency(total_credits_eur)}")

with info2:
    st.caption(f"Debits: {format_currency(total_debits_eur)}")

with info3:
    st.caption(f"Net flow: {format_currency(net_flow_eur)}")

with info4:
    st.caption(f"Rejection rate: {rejection_rate:.2f}%")

st.markdown("---")

st.markdown("### Monthly evolution")
fig_monthly = build_monthly_credit_debit_chart(df_filtered)
st.plotly_chart(fig_monthly, use_container_width=True)

st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### Volume by agency")
    fig_agency = build_agency_bar_chart(df_filtered)
    st.plotly_chart(fig_agency, use_container_width=True)

with col_right:
    st.markdown("### Volume by product")
    fig_product = build_product_bar_chart(df_filtered)
    st.plotly_chart(fig_product, use_container_width=True)

st.markdown("---")

col_pie, col_summary = st.columns([1.4, 1])

with col_pie:
    st.markdown("### Client distribution by segment")
    fig_segment = build_segment_pie_chart(df_filtered)
    st.plotly_chart(fig_segment, use_container_width=True)

with col_summary:
    st.markdown("### Executive highlights")

    seg_summary = (
        df_filtered.groupby("segment_nom", as_index=False)["client_id"]
        .nunique()
        .rename(columns={"client_id": "nb_clients"})
        .sort_values("nb_clients", ascending=False)
    )

    st.dataframe(
        seg_summary,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("")
    st.download_button(
        label="Download filtered data (CSV)",
        data=dataframe_to_csv_bytes(df_filtered),
        file_name="financecore_executive_filtered_data.csv",
        mime="text/csv",
    )

logger.info("Executive View rendered successfully.")