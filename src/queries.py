QUERY_DASHBOARD_BASE = """
SELECT * FROM vw_dashboard_base;
"""


def get_monthly_credit_debit_cte() -> str:
    return """
    WITH base AS (
        SELECT
            annee,
            mois,
            credit_amount_eur,
            debit_amount_eur
        FROM vw_dashboard_base
    ),
    monthly_summary AS (
        SELECT
            annee,
            mois,
            SUM(credit_amount_eur) AS total_credit_eur,
            SUM(debit_amount_eur) AS total_debit_eur
        FROM base
        GROUP BY annee, mois
    )
    SELECT *
    FROM monthly_summary
    ORDER BY annee, mois;
    """


def get_agency_volume_cte() -> str:
    return """
    WITH base AS (
        SELECT
            agence_nom,
            montant_eur
        FROM vw_dashboard_base
    )
    SELECT
        agence_nom,
        SUM(montant_eur) AS total_volume_eur
    FROM base
    GROUP BY agence_nom
    ORDER BY total_volume_eur DESC;
    """


def get_product_volume_cte() -> str:
    return """
    WITH base AS (
        SELECT
            produit_nom,
            montant_eur
        FROM vw_dashboard_base
    )
    SELECT
        produit_nom,
        SUM(montant_eur) AS total_volume_eur
    FROM base
    GROUP BY produit_nom
    ORDER BY total_volume_eur DESC;
    """


def get_segment_distribution_cte() -> str:
    return """
    WITH base AS (
        SELECT
            client_id,
            segment_nom
        FROM vw_dashboard_base
    )
    SELECT
        segment_nom,
        COUNT(DISTINCT client_id) AS nb_clients
    FROM base
    GROUP BY segment_nom
    ORDER BY nb_clients DESC;
    """


def get_risk_heatmap_source_cte() -> str:
    return """
    WITH base AS (
        SELECT
            score_credit_client,
            montant_eur,
            is_rejected,
            is_anomaly
        FROM vw_dashboard_base
    )
    SELECT *
    FROM base;
    """


def get_top_risk_clients_cte(limit: int = 10) -> str:
    return f"""
    WITH base AS (
        SELECT
            client_id,
            segment_nom,
            risque_nom,
            score_credit_client,
            montant_eur,
            is_rejected,
            is_anomaly
        FROM vw_dashboard_base
    ),
    client_summary AS (
        SELECT
            client_id,
            segment_nom,
            risque_nom,
            AVG(score_credit_client) AS score_credit_moyen,
            COUNT(*) AS nb_transactions,
            SUM(is_rejected) AS nb_rejets,
            SUM(CASE WHEN is_anomaly = TRUE THEN 1 ELSE 0 END) AS nb_anomalies,
            SUM(montant_eur) AS volume_total_eur
        FROM base
        GROUP BY client_id, segment_nom, risque_nom
    )
    SELECT *
    FROM client_summary
    ORDER BY nb_rejets DESC, nb_anomalies DESC, score_credit_moyen ASC
    LIMIT {limit};
    """