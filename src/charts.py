import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.config import PRGN_COLORS


RISK_COLOR_MAP = {
    "faible": "#1b7837",
    "low": "#1b7837",
    "moyen": "#a6dba0",
    "medium": "#a6dba0",
    "modere": "#a6dba0",
    "modéré": "#a6dba0",
    "eleve": "#762a83",
    "élevé": "#762a83",
    "high": "#762a83",
    "risque": "#762a83",
}


def get_base_layout(title: str) -> dict:
    return dict(
        title={
            "text": title,
            "x": 0.01,
            "xanchor": "left",
            "font": {"size": 18, "color": "#1f2937"},
        },
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(color="#1f2937", size=13),
        margin=dict(l=30, r=30, t=60, b=30),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="#e8eaf2",
            tickfont=dict(color="#4b5563"),
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#eef1f6",
            zeroline=False,
            linecolor="#e8eaf2",
            tickfont=dict(color="#4b5563"),
        ),
    )


def build_monthly_credit_debit_chart(df: pd.DataFrame) -> go.Figure:
    monthly = (
        df.groupby(["annee", "mois"], as_index=False)[["credit_amount_eur", "debit_amount_eur"]]
        .sum()
        .sort_values(["annee", "mois"])
    )

    monthly["period"] = (
        monthly["annee"].astype(int).astype(str)
        + "-"
        + monthly["mois"].astype(int).astype(str).str.zfill(2)
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=monthly["period"],
            y=monthly["credit_amount_eur"],
            mode="lines+markers",
            name="Credits",
            line=dict(color="#1b7837", width=3),
            marker=dict(size=7),
            hovertemplate="Period: %{x}<br>Credits: %{y:,.2f} €<extra></extra>",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=monthly["period"],
            y=monthly["debit_amount_eur"],
            mode="lines+markers",
            name="Debits",
            line=dict(color="#762a83", width=3),
            marker=dict(size=7),
            hovertemplate="Period: %{x}<br>Debits: %{y:,.2f} €<extra></extra>",
        )
    )

    fig.update_layout(**get_base_layout("Monthly evolution of credits and debits"))
    fig.update_xaxes(title=None)
    fig.update_yaxes(title="Amount (€)")
    return fig


def build_agency_bar_chart(df: pd.DataFrame) -> go.Figure:
    agency_df = (
        df.groupby("agence_nom", as_index=False)["montant_eur"]
        .apply(lambda s: s.abs().sum())
        .sort_values("montant_eur", ascending=False)
    )

    fig = px.bar(
        agency_df,
        x="agence_nom",
        y="montant_eur",
        color="montant_eur",
        color_continuous_scale="PRGn",
    )

    fig.update_layout(**get_base_layout("Total volume by agency"))
    fig.update_coloraxes(showscale=False)
    fig.update_xaxes(title=None)
    fig.update_yaxes(title="Volume (€)")
    return fig


def build_product_bar_chart(df: pd.DataFrame) -> go.Figure:
    product_df = (
        df.groupby("produit_nom", as_index=False)["montant_eur"]
        .apply(lambda s: s.abs().sum())
        .sort_values("montant_eur", ascending=False)
    )

    fig = px.bar(
        product_df,
        x="produit_nom",
        y="montant_eur",
        color="montant_eur",
        color_continuous_scale="PRGn",
    )

    fig.update_layout(**get_base_layout("Total volume by product"))
    fig.update_coloraxes(showscale=False)
    fig.update_xaxes(title=None)
    fig.update_yaxes(title="Volume (€)")
    return fig


def build_segment_pie_chart(df: pd.DataFrame) -> go.Figure:
    seg_df = (
        df.groupby("segment_nom", as_index=False)["client_id"]
        .nunique()
        .rename(columns={"client_id": "nb_clients"})
        .sort_values("nb_clients", ascending=False)
    )

    fig = px.pie(
        seg_df,
        names="segment_nom",
        values="nb_clients",
        hole=0.55,
        color="segment_nom",
        color_discrete_sequence=["#1b7837", "#a6dba0", "#762a83"],
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="%{label}<br>Clients: %{value}<br>Share: %{percent}<extra></extra>",
    )
    fig.update_layout(**get_base_layout("Client distribution by segment"))
    return fig


def build_risk_heatmap(df: pd.DataFrame) -> go.Figure:
    corr_df = df[["score_credit_client", "montant_eur", "is_rejected", "is_anomaly"]].copy()

    corr_df["is_rejected"] = pd.to_numeric(corr_df["is_rejected"], errors="coerce")
    corr_df["is_anomaly"] = pd.to_numeric(corr_df["is_anomaly"], errors="coerce")
    corr_df["montant_eur"] = corr_df["montant_eur"].abs()

    corr = corr_df.corr(numeric_only=True)

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="PRGn",
        aspect="auto",
    )

    fig.update_layout(**get_base_layout("Correlation heatmap"))
    return fig


def build_risk_scatter(df: pd.DataFrame) -> go.Figure:
    scatter_df = df.copy()
    scatter_df["risk_label_clean"] = (
        scatter_df["risque_nom"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    unique_risks = scatter_df["risk_label_clean"].dropna().unique().tolist()
    color_map = {risk: RISK_COLOR_MAP.get(risk, "#9970ab") for risk in unique_risks}

    fig = px.scatter(
        scatter_df,
        x="score_credit_client",
        y="montant_eur",
        color="risk_label_clean",
        color_discrete_map=color_map,
        hover_data=["client_id", "agence_nom", "produit_nom"],
        opacity=0.75,
    )

    fig.update_traces(marker=dict(size=9, line=dict(width=0.5, color="white")))
    fig.update_layout(**get_base_layout("Credit score vs transaction amount"))
    fig.update_xaxes(title="Credit score")
    fig.update_yaxes(title="Amount (€)")
    return fig


def build_top_risk_clients_table(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    risk_df = (
        df.groupby(["client_id", "segment_nom", "risque_nom"], as_index=False)
        .agg(
            score_credit_moyen=("score_credit_client", "mean"),
            nb_transactions=("transaction_id", "count"),
            nb_rejets=("is_rejected", "sum"),
            nb_anomalies=("is_anomaly", "sum"),
            volume_total_eur=("montant_eur", lambda s: s.abs().sum()),
        )
        .sort_values(
            by=["nb_rejets", "nb_anomalies", "score_credit_moyen"],
            ascending=[False, False, True],
        )
        .head(limit)
    )

    return risk_df
