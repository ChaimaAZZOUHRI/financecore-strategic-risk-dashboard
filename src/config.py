import os
from dataclasses import dataclass
from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    db_user: str = os.getenv("DB_USER", "postgres")
    db_password: str = os.getenv("DB_PASSWORD", "postgres")
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: str = os.getenv("DB_PORT", "5432")
    db_name: str = os.getenv("DB_NAME", "financecore_db")

    app_title: str = "FinanceCore SA Dashboard"
    executive_page_title: str = "Vue exécutive"
    risk_page_title: str = "Analyse des risques"

    default_start_year: int = 2022
    default_end_year: int = 2024


THEME = {
    "bg": "#f7f8fc",
    "card": "#ffffff",
    "border": "#e8eaf2",
    "text": "#1f2937",
    "muted": "#6b7280",
    "green_main": "#1b7837",
    "green_soft": "#a6dba0",
    "purple_main": "#762a83",
    "purple_dark": "#40004b",
    "purple_soft": "#c2a5cf",
}

PRGN_COLORS = [
    "#40004b",
    "#762a83",
    "#9970ab",
    "#c2a5cf",
    "#e7d4e8",
    "#d9f0d3",
    "#a6dba0",
    "#5aae61",
    "#1b7837",
    "#00441b",
]


settings = Settings()