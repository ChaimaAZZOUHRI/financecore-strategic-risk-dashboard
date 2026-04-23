# FinanceCore Strategic Risk Dashboard

A professional multi-page Streamlit dashboard for **strategic banking monitoring** and **risk analysis**, connected to a PostgreSQL database (`financecore_db`) through SQLAlchemy.

This project was developed to support decision-making at **FinanceCore SA** by transforming structured banking data into an interactive and visually clear dashboard for both executive monitoring and risk assessment.

---

## Overview

The dashboard is organized into two main modules:

### Executive View

A business-oriented page designed for high-level monitoring of operational and commercial activity.

It provides:
- total number of transactions
- total financial volume
- number of active clients
- average ticket
- monthly evolution of credits and debits
- volume by agency
- volume by product
- client distribution by segment

### Risk Analysis

A risk-oriented page focused on transaction behavior, rejection patterns, and anomaly detection.

It provides:
- rejection rate
- average credit score
- anomaly count
- correlation heatmap
- scatter plot of credit score vs transaction amount
- top 10 clients at risk
- risk category summary
- export of filtered data in CSV format

---

## Key features

- Multi-page Streamlit application
- PostgreSQL integration with SQLAlchemy
- Reusable modular architecture
- Dynamic sidebar filters
- KPI cards and interactive visualizations
- CSV export for filtered datasets
- Logging with Python `logging`
- Clean UI with a professional PRGn-inspired design language

---

## Project structure

```text
financecore-strategic-risk-dashboard/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│   ├── 1_Executive_View.py
│   └── 2_Risk_Analysis.py
│
├── src/
│   ├── charts.py
│   ├── config.py
│   ├── database.py
│   ├── filters.py
│   ├── kpis.py
│   ├── logger.py
│   ├── queries.py
│   └── utils.py
│
└── logs/
    └── app.log
```

---
## Technologies Used

This project was developed using the following technologies:

- Python
- Streamlit
- PostgreSQL
- SQLAlchemy
- Pandas
- Plotly
- python-dotenv
- logging

## Data Source

The dashboard is connected to the PostgreSQL database:

```text
financecore_db
```

It mainly relies on the analytical view:

```text
vw_dashboard_base
```

This view consolidates the banking transaction model into a structure suitable for filtering, KPI computation, and visualization.

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/ChaimaAZZOUHRI/financecore-strategic-risk-dashboard.git
cd financecore-strategic-risk-dashboard
```

### 2. Create and Activate a Virtual Environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create a Local `.env` File

Create a file named `.env` in the project root and add:

```env
DB_USER=postgres
DB_PASSWORD=your_real_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=financecore_db
```

Do not upload `.env` to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

## Filters Available

The dashboard includes interactive filters in the sidebar:

- Agency
- Client segment
- Product
- Year range

All visualizations and KPI cards react dynamically to the selected filters.

## Logging

The project uses Python’s `logging` module for better development practices.

Logs are written:

- To the terminal
- To `logs/app.log`

This helps monitor:

- Database connection status
- Data loading
- Page rendering
- Execution errors

## Design Approach

The interface was built to be:

- Clean
- Readable
- Elegant
- Decision-oriented

The visual style uses a PRGn-inspired palette, combining:

- Soft greens for positive or stable indicators
- Purple tones for risk-oriented insights
- Neutral backgrounds for clarity and readability

## Development Approach

The codebase follows a modular structure to improve maintainability and reusability.

Examples:

- `database.py` handles database connection and loading
- `filters.py` centralizes sidebar filter logic
- `kpis.py` contains KPI computation functions
- `charts.py` contains all visualization builders
- `utils.py` contains formatting and helper functions
- `logger.py` handles logging configuration

This structure supports cleaner development and easier future extension.
