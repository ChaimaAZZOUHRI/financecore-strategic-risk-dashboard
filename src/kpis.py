import pandas as pd

from src.utils import safe_divide


def compute_total_transactions(df: pd.DataFrame) -> int:
    return int(len(df))


def compute_total_volume_eur(df: pd.DataFrame) -> float:
    """
    Volume financier total en EUR (valeur absolue).
    """
    if "montant_eur" not in df.columns or df.empty:
        return 0.0
    return float(df["montant_eur"].abs().sum())


def compute_active_clients(df: pd.DataFrame) -> int:
    if "client_id" not in df.columns or df.empty:
        return 0
    return int(df["client_id"].nunique())


def compute_average_ticket_eur(df: pd.DataFrame) -> float:
    """
    Ticket moyen en EUR (valeur absolue).
    """
    if "montant_eur" not in df.columns or df.empty:
        return 0.0
    return float(df["montant_eur"].abs().mean())


def compute_net_flow_eur(df: pd.DataFrame) -> float:
    """
    Flux net signé en EUR.
    """
    if "montant_eur" not in df.columns or df.empty:
        return 0.0
    return float(df["montant_eur"].sum())


def compute_rejection_rate(df: pd.DataFrame) -> float:
    if "is_rejected" not in df.columns or df.empty:
        return 0.0
    return float(safe_divide(df["is_rejected"].sum(), len(df)) * 100)


def compute_average_credit_score(df: pd.DataFrame) -> float:
    if "score_credit_client" not in df.columns or df.empty:
        return 0.0
    return float(df["score_credit_client"].mean())


def compute_total_credits_eur(df: pd.DataFrame) -> float:
    if "credit_amount_eur" not in df.columns or df.empty:
        return 0.0
    return float(df["credit_amount_eur"].sum())


def compute_total_debits_eur(df: pd.DataFrame) -> float:
    if "debit_amount_eur" not in df.columns or df.empty:
        return 0.0
    return float(df["debit_amount_eur"].sum())


def compute_total_anomalies(df: pd.DataFrame) -> int:
    if "is_anomaly" not in df.columns or df.empty:
        return 0
    return int(df["is_anomaly"].sum())