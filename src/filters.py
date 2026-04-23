import pandas as pd
import streamlit as st

from src.config import settings


def render_sidebar_filters(df: pd.DataFrame) -> dict:
    """
    Affiche les filtres dans la sidebar et retourne les valeurs choisies.
    """
    st.sidebar.markdown("## Filtres")

    agences = sorted(df["agence_nom"].dropna().unique().tolist()) if "agence_nom" in df.columns else []
    segments = sorted(df["segment_nom"].dropna().unique().tolist()) if "segment_nom" in df.columns else []
    produits = sorted(df["produit_nom"].dropna().unique().tolist()) if "produit_nom" in df.columns else []

    if "annee" in df.columns and not df["annee"].dropna().empty:
        min_year = int(df["annee"].min())
        max_year = int(df["annee"].max())
    else:
        min_year = settings.default_start_year
        max_year = settings.default_end_year

    selected_agences = st.sidebar.multiselect(
        "Agence",
        options=agences,
        default=agences
    )

    selected_segments = st.sidebar.multiselect(
        "Segment client",
        options=segments,
        default=segments
    )

    selected_produits = st.sidebar.multiselect(
        "Produit",
        options=produits,
        default=produits
    )

    selected_years = st.sidebar.slider(
        "Période (années)",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year)
    )

    return {
        "agences": selected_agences,
        "segments": selected_segments,
        "produits": selected_produits,
        "years": selected_years,
    }


def apply_filters(
    df: pd.DataFrame,
    selected_agences: list[str],
    selected_segments: list[str],
    selected_produits: list[str],
    selected_years: tuple[int, int],
) -> pd.DataFrame:
    """
    Applique les filtres sélectionnés au DataFrame.
    """
    filtered_df = df.copy()

    if "agence_nom" in filtered_df.columns and selected_agences:
        filtered_df = filtered_df[filtered_df["agence_nom"].isin(selected_agences)]

    if "segment_nom" in filtered_df.columns and selected_segments:
        filtered_df = filtered_df[filtered_df["segment_nom"].isin(selected_segments)]

    if "produit_nom" in filtered_df.columns and selected_produits:
        filtered_df = filtered_df[filtered_df["produit_nom"].isin(selected_produits)]

    if "annee" in filtered_df.columns and selected_years:
        start_year, end_year = selected_years
        filtered_df = filtered_df[
            (filtered_df["annee"] >= start_year) &
            (filtered_df["annee"] <= end_year)
        ]

    return filtered_df