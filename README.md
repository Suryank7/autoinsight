# AutoInsight: Self-Updating Business Reporting Platform

> **Enterprise-Grade BI Solution** | **SQL -> ETL -> Power BI**

**AutoInsight** is a fully automated end-to-end analytics platform designed to monitor business performance without manual intervention. It integrates a normalized SQL backend, an automated ETL pipeline, and a suite of strategic Power BI dashboards.

## 🚀 Key Features
- **Automated Data Pipeline**: Raw SQL data is cleaned, transformed, and modeled into a Star Schema automatically.
- **Dynamic Intelligence**: DAX measures for MoM Growth, YoY Trends, and Rolling Averages update daily.
- **Role-Based Security**: Dynamic RLS ensures managers only see their regional data.
- **Production Ready**: Includes incremental refresh policies and failure alert protocols.

## 📂 Project Structure
```
/
├── sql/
│   ├── generate_schema.sql  # Database DDL (3NF)
│   ├── data_generator.py    # Python script to generate realistic synthetic data
│   └── data_output/         # Generated CSVs (Synthetic Data)
├── etl/
│   ├── transformation.pq    # Power Query M Logic (Star Schema)
│   └── python_etl.py        # Pandas ETL pipeline (Alternative)
├── model/
│   └── measures.dax         # Enterprise DAX Patterns & KPIs
└── docs/
    ├── DASHBOARD_SPEC.md          # 3-Page Dashboard Visual Specs
    └── ARCHITECTURE_AND_SECURITY.md # Security & Refresh Strategy
```

## 🛠️ Setup Instructions
1.  **Generate Data**: Run `python sql/data_generator.py`. This will create 2 years of realistic business data in `data_output/`.
2.  **ETL**: Run `python etl/python_etl.py` to see the aggregation logic in action.
3.  **Power BI**: 
    - Open Power BI Desktop.
    - Import the CSVs from `data_output/`.
    - Copy/Paste the logic from `etl/transformation.pq` into the Advanced Editor.
    - Create measures using `model/measures.dax`.

## 📊 Dashboard Portfolio
1.  **Executive Overview**: High-level KPI cards and trend analysis.
2.  **Sales & Operations**: Drill-down capabilities into Product and Employee performance.
3.  **Finance & Strategy**: Margin analysis and Budget vs Actuals.

---
*Created by [Your Name] - [Year]*
