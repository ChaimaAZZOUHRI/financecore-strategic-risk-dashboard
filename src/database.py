import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from src.config import settings
from src.logger import setup_logger


logger = setup_logger(__name__)


@st.cache_resource
def get_engine() -> Engine:
    """
    Crée et met en cache le moteur SQLAlchemy.
    """
    connection_url = (
        f"postgresql+psycopg2://{settings.db_user}:{settings.db_password}"
        f"@{settings.db_host}:{settings.db_port}/{settings.db_name}"
    )

    logger.info("Création du moteur SQLAlchemy.")
    return create_engine(connection_url)


def test_connection() -> bool:
    """
    Teste la connexion à PostgreSQL.
    """
    try:
        engine = get_engine()
        with engine.connect() as conn:
            result = conn.execute(text("SELECT current_database();"))
            db_name = result.scalar()

        logger.info("Connexion PostgreSQL réussie sur la base : %s", db_name)
        return True

    except Exception as exc:
        logger.error("Erreur de connexion PostgreSQL : %s", exc, exc_info=True)
        return False


@st.cache_data(show_spinner=False)
def load_dashboard_base() -> pd.DataFrame:
    """
    Charge la vue principale du dashboard.
    """
    query = "SELECT * FROM vw_dashboard_base;"

    try:
        engine = get_engine()
        df = pd.read_sql_query(query, engine)

        if "date_transaction" in df.columns:
            df["date_transaction"] = pd.to_datetime(
                df["date_transaction"], errors="coerce"
            )

        logger.info("Chargement de vw_dashboard_base réussi : %s lignes", len(df))
        return df

    except Exception as exc:
        logger.error(
            "Erreur lors du chargement de vw_dashboard_base : %s",
            exc,
            exc_info=True,
        )
        raise


@st.cache_data(show_spinner=False)
def run_query(query: str) -> pd.DataFrame:
    """
    Exécute une requête SQL et retourne un DataFrame.
    """
    try:
        engine = get_engine()
        df = pd.read_sql_query(query, engine)
        logger.info("Requête SQL exécutée avec succès.")
        return df

    except Exception as exc:
        logger.error(
            "Erreur lors de l'exécution d'une requête SQL : %s",
            exc,
            exc_info=True,
        )
        raise