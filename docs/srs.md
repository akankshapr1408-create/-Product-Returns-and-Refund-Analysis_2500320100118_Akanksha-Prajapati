# Software Requirements Specification (SRS)

**Project:** Product Returns and Refund Analysis  
**Author:** Akanksha Prajapati (2500320100118)  

---

## 1. Introduction

### 1.1 Purpose
This document specifies the functional, non-functional, data, and acceptance requirements for the Product Returns and Refund Analysis project. It serves as a reference for building, testing, and evaluating the Python pipeline, SQL database, and reporting dashboards.

### 1.2 Scope
The system ingests raw retail order and return CSV files, cleans and validates them without silent deletions, loads them into a star-schema database, computes return and refund KPIs, produces visual charts and an interactive Streamlit dashboard, and supports downstream reporting in Power BI and Excel.

---

## 2. Overall Description

### 2.1 Users
- **Business / Operations Manager:** Reviews monthly return trends, regional performance, and top return reasons to reduce refund losses.
- **Category / Product Analyst:** Inspects high-return SKUs, discount impact, and product quality issues.
- **Data Analyst / Evaluator:** Runs scripts, inspects SQL queries, verifies reconciliation tests, and checks data-quality logs.

### 2.2 Assumptions
- All raw files are UTF-8 CSVs placed inside `data/raw/`.
- Each valid return maps to an existing `order_id` in the orders table; any return without a matching order is treated as an orphan record and quarantined rather than guessed or deleted.
- Currency values represent INR (or a single consistent unit) with no multi-currency conversion required.

### 2.3 Constraints
- Must run locally using standard open-source Python libraries (`pandas`, `matplotlib`, `sqlite3`, `streamlit`) plus Power BI Desktop and Excel for BI deliverables.
- All code must be reproducible using a fixed random seed (`42`) for synthetic data generation.
- Every number reported in the README and final report must come directly from pipeline outputs.

---

## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR1 | Generate seeded raw CSV files (`dim_customers.csv`, `dim_products.csv`, `raw_orders.csv`, `raw_returns.csv`) into `data/raw/` with realistic data-quality flaws. | High |
| FR2 | Clean raw files via `scripts/clean_data.py`, standardizing text casing, date formats, missing fields, invalid numbers, and duplicates, and output cleaned star-schema CSVs to `data/clean/`. | High |
| FR3 | Log every cleaning rule and exact affected row count in `reports/data_quality_log.csv`, and save unmatched return rows to `data/clean/orphan_returns.csv`. | High |
| FR4 | Build a SQLite database (`data/returns_analysis.db`) from `sql/schema.sql` with primary keys, foreign keys, and CHECK constraints, and provide equivalent Oracle DDL (`sql/oracle_schema.sql`). | High |
| FR5 | Execute 7 analytical SQL queries covering joins, grouping, `CASE` expressions, `LAG` window comparisons, return rates by product/category, top 5 return reasons, and orphan return reporting, saving results as CSVs. | High |
| FR6 | Compute KPI metrics into `reports/kpis.json` and export 4 labeled PNG charts (monthly trend, by region, by category, and problem area). | High |
| FR7 | Provide an explained Jupyter notebook (`notebooks/returns_analysis.ipynb`) walking through the analysis with insights and recommendations. | Medium |
| FR8 | Provide an interactive Streamlit dashboard (`app/streamlit_app.py`) with sidebar filters, 4 KPI tiles, 3 reactive charts, and a data-source caption. | Medium |
| FR9 | Document step-by-step instructions for Power BI modeling, DAX measures, 3-page report layout, and Excel Power Query + PivotTable cross-checks. | Medium |
| FR10 | Run automated pipeline checks in `tests/test_pipeline.py` and export results to `reports/test_results.csv`. | High |

---

## 4. Non-Functional Requirements

| ID | Requirement | How Measured |
|---|---|---|
| NFR1 | **Reproducibility:** Re-running data generation and cleaning must produce identical row counts and KPIs. | Run `generate_data.py` and `clean_data.py` twice and compare `kpis.json` values (0 difference). |
| NFR2 | **Data Integrity:** No duplicate primary keys, missing required fields, or orphaned foreign keys in cleaned star-schema tables. | `tests/test_pipeline.py` key, null, range, and referential checks all report `PASS`. |
| NFR3 | **Cross-Tool Consistency:** Python KPI totals must match SQL query totals. | `tests/test_pipeline.py` compares Python and SQL net revenue and refund totals (tolerance <= 0.01). |
| NFR4 | **Auditability:** Zero silent row drops during cleaning. | Sum of cleaned rows + duplicates removed + quarantined orphans equals raw row count, verified in `data_quality_log.csv`. |
| NFR5 | **Usability:** Charts and dashboards must use clear titles, axis labels, and readable color contrast. | Visual inspection of PNG charts, Streamlit UI, and Power BI formatting rules. |

---

## 5. Data Requirements
- **Star Schema Tables:** `dim_date`, `dim_customers`, `dim_products`, `dim_reason`, `fact_orders`, `fact_returns`, plus `orphan_returns` for audit tracking.
- **Required Keys:** Unique `order_id` in `fact_orders`, unique `return_id` in `fact_returns`, valid `date_key`, `customer_id`, `product_id`, and `reason_id` foreign keys.
- **Value Rules:** `quantity > 0`, `unit_price > 0`, `0 <= discount_pct <= 1`, `return_qty > 0`, `refund_amount >= 0`, `return_date >= order_date`.

---

## 6. Acceptance Criteria
1. Return rate per product and category is calculated accurately and matches manual verification for 5 sample products.
2. Top 5 return reasons are clearly ranked by count and refund value.
3. All orphan return rows, partial returns, and repeated returns are handled and explicitly reported.
4. Automated test suite (`tests/test_pipeline.py`) passes all test cases and outputs `reports/test_results.csv`.
5. All documentation, SQL scripts, notebook, dashboard, and reports are complete and pushed to GitHub.
