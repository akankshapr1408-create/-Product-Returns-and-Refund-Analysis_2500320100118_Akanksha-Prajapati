# Project Synopsis: Product Returns and Refund Analysis

**Student:** Akanksha Prajapati (Roll No. 2500320100118)  
**Program:** B.Tech 2nd Year (Data Analytics)  
**Domain:** Retail and E-Commerce  

---

## 1. Problem
E-commerce teams lose a noticeable share of revenue to product returns and refunds, yet raw order and return logs are messy and disconnected. Without linking returns back to orders, products, regions, and reasons, teams cannot tell whether refunds are driven by product defects, sizing mismatches, shipping damage, or heavy discounting.

## 2. Objectives
- Clean raw order, return, customer, and product files in Python and record every fix in a data-quality log.
- Model the cleaned data as a star schema in SQLite and Oracle-compatible SQL, then answer key business questions using joins, grouping, conditional logic, and window functions.
- Reconcile totals across Python, SQL, Excel, and Power BI, and manually verify return rates for 5 products.
- Present findings through static charts, a Jupyter notebook, a Streamlit app, and Power BI / Excel dashboards.

## 3. Scope

**In Scope:**
- Synthetic 2024 retail orders and returns dataset (with realistic injected quality issues such as duplicates, mixed dates, negative numbers, missing reasons, partial returns, repeated returns, and orphan returns).
- Data cleaning, star-schema modeling, SQL analytics, automated pipeline tests, interactive Streamlit app, Power BI data model + DAX + 3-page report plan, and Excel Power Query workflow.

**Out of Scope:**
- Real-time payment gateway integration or live warehouse API connections.
- Machine learning return-prediction models or automated refund approval workflows.

## 4. Data Source
A seeded synthetic e-commerce dataset (`seed = 42`) generated into `data/raw/` with four source tables: `dim_customers.csv`, `dim_products.csv`, `raw_orders.csv`, and `raw_returns.csv`. Cleaned tables and quarantined orphan returns are stored in `data/clean/`.

## 5. Tools
- **Python (`pandas`, `matplotlib`, `sqlite3`, `streamlit`, `jupyter`)** for data generation, cleaning, analysis, charts, testing, and the web dashboard.
- **SQL (SQLite & Oracle SQL)** for relational modeling, constraints, views, and analytical queries.
- **Microsoft Excel** (Power Query, PivotTables, Slicers, and cross-check formulas).
- **Microsoft Power BI Desktop** (Star schema relationships, DAX measures, and a 3-page interactive report).
- **Git & GitHub** for version control and submission.

## 6. Deliverables
1. Problem statement, KPI definitions, synopsis, SRS, and data dictionary.
2. Seeded raw dataset generator and Python cleaning script with `data_quality_log.csv`.
3. Star-schema DDL and analytical queries for SQLite and Oracle SQL.
4. KPI summary (`kpis.json`), 4 PNG charts, and an explained Jupyter notebook.
5. Interactive Streamlit dashboard (`app/streamlit_app.py`).
6. Power BI modeling/report guide and Excel Power Query guide.
7. Automated test suite (`tests/test_pipeline.py`) with `test_results.csv`.
8. Final project report, README, and GitHub repository.

## 7. Six-Week Plan

| Week | Focus Area | Key Output |
|---|---|---|
| Week 1 | Topic selection, problem framing, synopsis, SRS | `problem_and_kpis.md`, `synopsis.md`, `srs.md` |
| Week 2 | Raw dataset design, data dictionary, cleaning pipeline | `generate_data.py`, `clean_data.py`, `data_quality_log.csv` |
| Week 3 | Star schema design, SQLite & Oracle DDL, SQL queries | `schema.sql`, `queries.sql`, `oracle_*.sql` |
| Week 4 | Python KPI analysis, charts, Jupyter notebook | `analyze.py`, `kpis.json`, 4 PNGs, `.ipynb` |
| Week 5 | Streamlit app, Power BI model/DAX, Excel workbook steps | `streamlit_app.py`, `powerbi_guide.md`, `excel_guide.md` |
| Week 6 | Pipeline testing, final review, report, GitHub push | `test_pipeline.py`, `final_report.md`, `README.md` |

## 8. Expected Outcome
An end-to-end, reproducible analytics project that quantifies return rates and refund losses across months, regions, categories, products, and return reasons, with reconciled numbers across Python, SQL, Excel, and Power BI.
