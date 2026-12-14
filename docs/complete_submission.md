# Complete Project Submission: Product Returns and Refund Analysis

Student: Akanksha Prajapati (Roll No. 2500320100118)  
Program: B.Tech 2nd Year (Data Analytics)  
Repository: https://github.com/akankshapr1408-create/-Product-Returns-and-Refund-Analysis_2500320100118_Akanksha-Prajapati.git


---

## Section: README Overview

# Product Returns and Refund Analysis

Name: Akanksha Prajapati  
Roll No.: 2500320100118  
Course: B.Tech 2nd Year (Data Analytics)

## Problem
In online retail, a lot of revenue gets wiped out when customers send products back for refunds. In many setups, order logs and return logs are exported separately and contain messy dates, duplicate rows, negative numbers, missing reasons, and return records that do not match any order. I built this project using Python, SQLite/Oracle SQL, Excel, and Power BI to clean the data without losing records, measure return rates and refund losses, and find out which products, regions, and reasons cause the biggest hit.

## Key Results
- Out of 2,400 clean orders (3,942 units sold), 514 orders (21.42%) had at least one return. Because some orders had more than one return event, there were 538 valid returns in total, covering 786 returned units (a 19.94% unit return rate).
- Net sales came to INR 6,606,364.90 (down from INR 7,107,208.00 gross sales before discounts). Refunds totaled INR 1,371,941.45, which is 20.77% of net sales, leaving INR 5,234,423.45 in net revenue after refunds. On average, customers returned items 12.69 days after ordering.
- Apparel had the highest unit return rate at 28.94% (INR 379,503.75 refunded), followed by Footwear at 24.15% (INR 342,389.10) and Home & Kitchen at 20.91% (INR 255,148.65). Accessories had the lowest rate at 10.66%.
- Among regions, West had the largest refund loss at INR 453,477.50 (23.14% order return rate), while North had the lowest at INR 256,707.65 (17.76%). October 2024 was the peak month with a 25.18% order return rate and INR 189,166.95 in refunds (26.29% refund rate).
- The top 5 return reasons were:
  1. Wrong Size (130 returns, INR 368,180.90, 26.84% of total refunds)
  2. Damaged in Transit (80 returns, INR 224,108.00, 16.34%)
  3. Changed Mind (80 returns, INR 173,532.60, 12.65%)
  4. Not as Described (64 returns, INR 134,528.20, 9.81%)
  5. Defective Item (63 returns, INR 170,335.25, 12.42%)
- Of the 538 valid returns, 431 were full returns and 107 were partial returns. There were 24 orders with repeated returns, plus 12 orphan return rows (INR 17,293.09) with no matching order ID that were moved to `data/clean/orphan_returns.csv`. All 6 automated tests (`T01` to `T06`) passed.

## Folder Structure

```text
Product-Returns-and-Refund-Analysis_2500320100118_Akanksha-Prajapati/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   │   ├── dim_customers.csv
│   │   ├── dim_products.csv
│   │   ├── raw_orders.csv
│   │   └── raw_returns.csv
│   ├── clean/
│   │   ├── dim_customers.csv
│   │   ├── dim_date.csv
│   │   ├── dim_products.csv
│   │   ├── dim_reason.csv
│   │   ├── fact_orders.csv
│   │   ├── fact_returns.csv
│   │   └── orphan_returns.csv
│   └── returns_analysis.db
├── docs/
│   ├── data_dictionary.csv
│   ├── data_dictionary.md
│   ├── data_model.md
│   ├── excel_guide.md
│   ├── final_report.md
│   ├── powerbi_guide.md
│   ├── problem_and_kpis.md
│   ├── srs.md
│   └── synopsis.md
├── notebooks/
│   └── returns_analysis.ipynb
├── reports/
│   ├── charts/
│   │   ├── by_category.png
│   │   ├── by_region.png
│   │   ├── monthly_trend.png
│   │   └── problem_area.png
│   ├── query_results/
│   │   ├── q1_monthly_returns_mom.csv
│   │   ├── q2_category_return_rate.csv
│   │   ├── q3_product_return_rate.csv
│   │   ├── q4_region_return_summary.csv
│   │   ├── q5_top_5_return_reasons.csv
│   │   ├── q6_discount_band_impact.csv
│   │   └── q7_partial_repeated_and_orphans.csv
│   ├── data_quality_log.csv
│   ├── five_product_verification.csv
│   ├── kpis.json
│   └── test_results.csv
├── scripts/
│   ├── analyze.py
│   ├── clean_data.py
│   ├── generate_data.py
│   └── load_and_query.py
├── sql/
│   ├── oracle_queries.sql
│   ├── oracle_schema.sql
│   ├── queries.sql
│   └── schema.sql
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run in 5 Steps

1. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```
2. Generate the seeded raw dataset (`seed = 42`) and run the cleaning script:
   ```bash
   python scripts/generate_data.py
   python scripts/clean_data.py
   ```
3. Build the SQLite database and export all 7 SQL query results to CSV:
   ```bash
   python scripts/load_and_query.py
   ```
4. Calculate KPIs, export the 4 PNG charts, and run the test suite:
   ```bash
   python scripts/analyze.py
   python tests/test_pipeline.py
   ```
5. Start the Streamlit dashboard:
   ```bash
   streamlit run app/streamlit_app.py
   ```

## Data Source
The dataset is generated with `scripts/generate_data.py` using a fixed random seed (`42`). It contains 400 customers, 40 products across 5 categories, 2,400 unique 2024 orders (plus 18 duplicate order rows), and 538 matched returns (plus 10 duplicate return rows and 12 orphan returns).

## Assumptions
- All prices and refund values are in Indian Rupees (INR), so no currency conversion is needed.
- Valid returns must link to a real `order_id` in `fact_orders`. Unmatched return rows are saved in `data/clean/orphan_returns.csv` for audit instead of being deleted.
- When a raw return had a `return_date` earlier than its `order_date` (10 rows), it was adjusted to `order_date + 3 days` and recorded in the quality log.
- Blank `discount_pct` entries default to `0.0`, and blank `return_reason` entries are labeled `Unspecified`.

## AI Usage
I used AI assistance to help draft starter Python and SQL code, check Oracle vs. SQLite syntax differences, and organize the documentation. All scripts, SQL queries, charts, KPI figures, and pipeline tests (`reports/test_results.csv`) were run and verified locally.

## Demo Link
Demo video link: (To be added after recording)


---

## Section: Problem Statement, Objectives, and KPIs

# Problem Statement, Objectives, and Business Questions

## Problem Statement

Online retail orders frequently come back as returns, which cuts into net revenue and adds extra shipping and handling costs. Right now, raw order and return records sit in separate files with formatting mistakes, missing values, duplicate entries, and unmatched return rows, making it hard to see which products or regions cause the biggest refund losses. This project uses Python, SQL, Excel, and Power BI to clean the records, track return rates and refund amounts, and highlight the top reasons behind returns so the business can reduce avoidable losses.

## Measurable Objectives

1. Clean 100% of raw order and return records with repeatable Python rules, fixing formatting, missing fields, and invalid numbers while logging every affected row and moving orphan returns to a separate file instead of dropping them silently.
2. Build a star-schema database in SQLite (along with Oracle-ready DDL and queries) where Python KPI totals match SQL totals within 0.01% and every fact row links cleanly to a dimension row.
3. Calculate core return and refund KPIs (overall return rate, unit return rate, refund rate, and top 5 return reasons) and manually cross-check return rates for 5 sample products.
4. Create an interactive Streamlit dashboard, a 3-page Power BI report plan, and an Excel dashboard layout with slicers so users can filter results by region, category, month, and return reason.

## Five Business Questions

1. How do order counts, return rates, and total refund amounts change from month to month across the year?
2. Which product categories and individual products have the highest return rates and refund losses?
3. How do return rates and refund percentages compare across the North, South, East, and West regions?
4. What are the top 5 reasons customers return items, and how much refund value does each reason account for?
5. Do discounted orders come back more often than full-price orders, and how many returns are partial or repeated?

## KPI Definitions

| KPI | Formula | Purpose |
|---|---|---|
| Total Orders | Count of unique `order_id` in `fact_orders` | Measures overall order volume |
| Units Sold | Sum of `quantity` in `fact_orders` | Tracks total units shipped |
| Net Sales Amount | Sum of `net_amount` (`quantity * unit_price * (1 - discount_pct)`) | Measures revenue after discounts, before refunds |
| Total Returns | Count of unique `return_id` in `fact_returns` | Tracks valid matched return transactions |
| Returned Units | Sum of `return_qty` in `fact_returns` | Tracks units sent back (includes partial returns) |
| Order Return Rate (%) | `(Orders with at least one return / Total Orders) * 100` | Share of orders resulting in a return |
| Unit Return Rate (%) | `(Returned Units / Units Sold) * 100` | Share of sold units returned |
| Total Refund Amount | Sum of `refund_amount` in `fact_returns` | Direct revenue lost to customer refunds |
| Refund Rate (%) | `(Total Refund Amount / Net Sales Amount) * 100` | Percentage of net sales refunded |
| Avg Days to Return | Mean of `days_to_return` (`return_date - order_date`) | Shows how quickly customers send items back |
| Orphan Return Count | Count of rows in `orphan_returns` (no matching `order_id`) | Flags data-integrity gaps for audit |


---

## Section: Project Synopsis

# Project Synopsis: Product Returns and Refund Analysis

Student: Akanksha Prajapati (Roll No. 2500320100118)  
Program: B.Tech 2nd Year (Data Analytics)  
Domain: Retail and E-Commerce

## 1. Problem
E-commerce stores lose a noticeable share of revenue to product returns and refunds, yet raw order and return logs are messy and disconnected. Without linking returns back to orders, products, regions, and reasons, teams cannot tell whether refunds are driven by product defects, sizing mismatches, shipping damage, or heavy discounting.

## 2. Objectives
- Clean raw order, return, customer, and product files in Python and record every fix in a data-quality log.
- Model the cleaned data as a star schema in SQLite and Oracle-compatible SQL, then answer business questions using joins, grouping, conditional logic, and window functions.
- Match totals across Python, SQL, Excel, and Power BI, and double-check return rates for 5 products.
- Present the findings through charts, a Jupyter notebook, a Streamlit app, and Power BI / Excel dashboards.

## 3. Scope

What is included:
- A synthetic 2024 retail orders and returns dataset with realistic quality issues (duplicates, mixed dates, negative numbers, missing reasons, partial returns, repeated returns, and orphan returns).
- Data cleaning, star-schema modeling, SQL analytics, automated pipeline tests, an interactive Streamlit app, a Power BI data model + DAX + 3-page report guide, and an Excel Power Query guide.

What is outside the scope:
- Live payment gateway or warehouse API connections.
- Machine learning return-prediction models or automated refund approval systems.

## 4. Data Source
A seeded synthetic e-commerce dataset (`seed = 42`) generated into `data/raw/` with four source files: `dim_customers.csv`, `dim_products.csv`, `raw_orders.csv`, and `raw_returns.csv`. Cleaned tables and unmatched orphan returns are written to `data/clean/`.

## 5. Tools
- Python (`pandas`, `matplotlib`, `sqlite3`, `streamlit`, `jupyter`) for data generation, cleaning, analysis, charts, testing, and the dashboard app.
- SQL (SQLite and Oracle SQL) for table design, constraints, views, and analytical queries.
- Microsoft Excel (Power Query, PivotTables, Slicers, and cross-check formulas).
- Microsoft Power BI Desktop (star-schema relationships, DAX measures, and a 3-page report).
- Git and GitHub for version control.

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
| Week 2 | Raw dataset design, data dictionary, cleaning script | `generate_data.py`, `clean_data.py`, `data_quality_log.csv` |
| Week 3 | Star schema design, SQLite & Oracle DDL, SQL queries | `schema.sql`, `queries.sql`, `oracle_*.sql` |
| Week 4 | Python KPI analysis, charts, Jupyter notebook | `analyze.py`, `kpis.json`, 4 PNGs, `.ipynb` |
| Week 5 | Streamlit app, Power BI model/DAX, Excel steps | `streamlit_app.py`, `powerbi_guide.md`, `excel_guide.md` |
| Week 6 | Pipeline testing, final review, report, GitHub push | `test_pipeline.py`, `final_report.md`, `README.md` |

## 8. Expected Outcome
A complete, reproducible analytics project that measures return rates and refund losses across months, regions, categories, products, and return reasons, with matching totals across Python, SQL, Excel, and Power BI.


---

## Section: Software Requirements Specification (SRS)

# Software Requirements Specification (SRS)

Project: Product Returns and Refund Analysis  
Author: Akanksha Prajapati (2500320100118)

## 1. Introduction

### 1.1 Purpose
This document lists the functional, non-functional, data, and acceptance requirements for the Product Returns and Refund Analysis project. It acts as a checklist for building and testing the Python scripts, SQL database, and reporting dashboards.

### 1.2 Scope
The system reads raw retail order and return CSV files, cleans and validates them without silently deleting rows, loads them into a star-schema database, computes return and refund KPIs, creates charts and a Streamlit app, and provides guides for Power BI and Excel reporting.

## 2. Overall Description

### 2.1 Users
- Business or Operations Manager: Reviews monthly return trends, regional differences, and top return reasons to cut down refund losses.
- Category or Product Analyst: Checks high-return items, discount effects, and quality complaints.
- Data Analyst or Evaluator: Runs scripts, reviews SQL queries, checks test results, and inspects the data-quality log.

### 2.2 Assumptions
- Raw files are UTF-8 CSVs saved in `data/raw/`.
- Each valid return connects to an existing `order_id` in the orders table. Any return without a matching order is treated as an orphan record and moved aside rather than guessed or deleted.
- All prices and refund amounts are in INR with no currency conversion needed.

### 2.3 Constraints
- Must run locally with standard Python libraries (`pandas`, `matplotlib`, `sqlite3`, `streamlit`), plus Power BI Desktop and Excel for BI reports.
- Synthetic data generation must use a fixed random seed (`42`) so results stay reproducible.
- All figures quoted in the README and final report must come directly from generated outputs.

## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR1 | Generate seeded raw CSV files (`dim_customers.csv`, `dim_products.csv`, `raw_orders.csv`, `raw_returns.csv`) in `data/raw/` with realistic data-quality flaws. | High |
| FR2 | Clean raw files via `scripts/clean_data.py`, fixing text casing, date formats, missing values, invalid numbers, and duplicates, and save cleaned tables to `data/clean/`. | High |
| FR3 | Log every cleaning rule and affected row count in `reports/data_quality_log.csv`, and save unmatched return rows to `data/clean/orphan_returns.csv`. | High |
| FR4 | Create a SQLite database (`data/returns_analysis.db`) from `sql/schema.sql` with primary keys, foreign keys, and CHECK constraints, plus equivalent Oracle DDL (`sql/oracle_schema.sql`). | High |
| FR5 | Run 7 SQL queries using joins, grouping, `CASE` expressions, `LAG` window functions, return rates by product/category, top 5 return reasons, and orphan return counts, saving each output as CSV. | High |
| FR6 | Compute KPI metrics into `reports/kpis.json` and save 4 labeled PNG charts (monthly trend, by region, by category, and problem area). | High |
| FR7 | Provide an explained Jupyter notebook (`notebooks/returns_analysis.ipynb`) walking through the analysis with insights and recommendations. | Medium |
| FR8 | Build an interactive Streamlit dashboard (`app/streamlit_app.py`) with sidebar filters, 4 KPI tiles, 3 reactive charts, and a data-source caption. | Medium |
| FR9 | Document step-by-step instructions for Power BI modeling, DAX measures, a 3-page report layout, and Excel Power Query + PivotTable cross-checks. | Medium |
| FR10 | Run automated pipeline checks in `tests/test_pipeline.py` and export results to `reports/test_results.csv`. | High |

## 4. Non-Functional Requirements

| ID | Requirement | How Measured |
|---|---|---|
| NFR1 | Reproducibility: Re-running data generation and cleaning must produce identical row counts and KPIs. | Run `generate_data.py` and `clean_data.py` twice and compare `kpis.json` values (0 difference). |
| NFR2 | Data Integrity: No duplicate primary keys, missing required fields, or broken foreign keys in cleaned star-schema tables. | `tests/test_pipeline.py` key, null, range, and foreign-key checks all report `PASS`. |
| NFR3 | Cross-Tool Consistency: Python KPI totals must match SQL query totals. | `tests/test_pipeline.py` compares Python and SQL net revenue and refund totals (tolerance <= 0.01). |
| NFR4 | Audit Tracking: No silent row drops during cleaning. | Cleaned rows + duplicates removed + quarantined orphans match the raw row counts in `data_quality_log.csv`. |
| NFR5 | Usability: Charts and dashboards must use clear titles, axis labels, and readable colors. | Visual check of PNG charts, Streamlit UI, and Power BI formatting rules. |

## 5. Data Requirements
- Star Schema Tables: `dim_date`, `dim_customers`, `dim_products`, `dim_reason`, `fact_orders`, `fact_returns`, plus `orphan_returns` for audit tracking.
- Required Keys: Unique `order_id` in `fact_orders`, unique `return_id` in `fact_returns`, and valid `date_key`, `customer_id`, `product_id`, and `reason_id` foreign keys.
- Value Rules: `quantity > 0`, `unit_price > 0`, `0 <= discount_pct <= 1`, `return_qty > 0`, `refund_amount >= 0`, `return_date >= order_date`.

## 6. Acceptance Criteria
1. Return rate per product and category is calculated accurately and verified against 5 sample products.
2. Top 5 return reasons are ranked clearly by count and refund amount.
3. Orphan return rows, partial returns, and repeated returns are handled properly and reported.
4. Automated test suite (`tests/test_pipeline.py`) passes all test cases and saves `reports/test_results.csv`.
5. All documentation, SQL scripts, notebook, dashboard, and reports are complete and pushed to GitHub.


---

## Section: Data Dictionary

# Data Dictionary (P5)

This data dictionary documents every table and column in the cleaned star schema (`data/clean/`). A CSV copy is also saved at `docs/data_dictionary.csv` for direct import into Excel.

| Table | Column | Type | Description | Example / Rule |
|---|---|---|---|---|
| `dim_date` | `date_key` | INTEGER | Surrogate primary key in YYYYMMDD format | `20240315` (PK; unique) |
| `dim_date` | `full_date` | TEXT (DATE) | Calendar date in ISO format | `2024-03-15` (`YYYY-MM-DD`) |
| `dim_date` | `year` | INTEGER | Four-digit calendar year | `2024` |
| `dim_date` | `quarter` | INTEGER | Calendar quarter number | `1` to `4` |
| `dim_date` | `month` | INTEGER | Calendar month number | `1` to `12` |
| `dim_date` | `month_name` | TEXT | Abbreviated three-letter month name | `Mar` |
| `dim_date` | `day_of_week` | TEXT | Full weekday name | `Friday` |
| `dim_date` | `is_weekend` | INTEGER | Binary indicator (1 = Sat/Sun) | `0` or `1` |
| `dim_customers` | `customer_id` | TEXT | Unique customer identifier | `C0001` (PK) |
| `dim_customers` | `customer_name` | TEXT | Full name of the customer | `Aarav Sharma` |
| `dim_customers` | `segment` | TEXT | Customer segment classification | `Consumer` / `Corporate` / `Home Office` |
| `dim_customers` | `region` | TEXT | Standardized sales region | `North` / `South` / `East` / `West` |
| `dim_customers` | `city` | TEXT | Customer city inside the assigned region | `Mumbai` |
| `dim_customers` | `signup_date` | TEXT (DATE) | Date customer account was created | `2023-04-12` |
| `dim_products` | `product_id` | TEXT | Unique SKU identifier | `P001` (PK) |
| `dim_products` | `product_name` | TEXT | Catalog product display name | `Wireless Earbuds Pro` |
| `dim_products` | `category` | TEXT | Top-level product category | `Electronics`, `Apparel`, `Footwear`, `Home & Kitchen`, `Accessories` |
| `dim_products` | `sub_category` | TEXT | Secondary product group under category | `Audio` |
| `dim_products` | `unit_price` | REAL | Standard catalog selling price per unit in INR | `2499.00` (`> 0`) |
| `dim_products` | `unit_cost` | REAL | Unit procurement cost in INR | `1450.00` (`>= 0`) |
| `dim_reason` | `reason_id` | TEXT | Unique return reason key | `RSN01` (PK) |
| `dim_reason` | `return_reason` | TEXT | Standardized reason stated for the return | `Wrong Size`, `Defective Item`, `Unspecified` |
| `dim_reason` | `reason_group` | TEXT | Higher-level grouping of return causes | `Fit & Sizing`, `Product Quality`, `Logistics` |
| `fact_orders` | `order_id` | TEXT | Unique order identifier | `ORD00001` (PK) |
| `fact_orders` | `date_key` | INTEGER | Order date key linking to `dim_date` | `20240519` (FK) |
| `fact_orders` | `order_date` | TEXT (DATE) | Standardized order date | `2024-05-19` |
| `fact_orders` | `customer_id` | TEXT | Customer key linking to `dim_customers` | `C0142` (FK) |
| `fact_orders` | `product_id` | TEXT | Product key linking to `dim_products` | `P010` (FK) |
| `fact_orders` | `region` | TEXT | Order delivery region | `West` (backfilled from customer if blank) |
| `fact_orders` | `payment_method` | TEXT | Standardized payment channel | `UPI`, `Credit Card`, `Debit Card`, `Net Banking`, `COD` |
| `fact_orders` | `quantity` | INTEGER | Number of units ordered | `2` (`> 0`) |
| `fact_orders` | `unit_price` | REAL | Unit price applied on the order in INR | `1899.00` (`> 0`) |
| `fact_orders` | `discount_pct` | REAL | Fractional discount rate applied | `0.15` (`0 <= discount_pct <= 1`) |
| `fact_orders` | `gross_amount` | REAL | Pre-discount order total (`quantity * unit_price`) | `3798.00` |
| `fact_orders` | `discount_amount` | REAL | Discount value deducted (`gross_amount * discount_pct`) | `569.70` |
| `fact_orders` | `net_amount` | REAL | Net revenue after discount (`gross_amount - discount_amount`) | `3228.30` |
| `fact_orders` | `order_status` | TEXT | Order fulfillment or return outcome | `Delivered`, `Returned`, `Partially Returned` |
| `fact_returns` | `return_id` | TEXT | Unique return event identifier | `RET00001` (PK) |
| `fact_returns` | `order_id` | TEXT | Parent order identifier linking to `fact_orders` | `ORD00012` (FK) |
| `fact_returns` | `date_key` | INTEGER | Return date key linking to `dim_date` | `20240602` (FK) |
| `fact_returns` | `return_date` | TEXT (DATE) | Standardized date return was logged | `2024-06-02` (`>= order_date`) |
| `fact_returns` | `customer_id` | TEXT | Customer key linking to `dim_customers` | `C0142` (FK) |
| `fact_returns` | `product_id` | TEXT | Product key linking to `dim_products` | `P010` (FK) |
| `fact_returns` | `reason_id` | TEXT | Return reason key linking to `dim_reason` | `RSN08` (FK) |
| `fact_returns` | `return_qty` | INTEGER | Number of units returned in this event | `1` (`1 <= return_qty <= quantity`) |
| `fact_returns` | `refund_amount` | REAL | Refund issued to customer in INR | `1614.15` (`>= 0`) |
| `fact_returns` | `return_type` | TEXT | Indicates full or partial unit return | `Full` / `Partial` |
| `fact_returns` | `return_status` | TEXT | Current processing status of the return | `Refunded`, `Approved`, `In Inspection` |
| `fact_returns` | `condition_received` | TEXT | Physical condition reported at warehouse | `Opened - Good`, `Defective`, `Damaged`, `Unopened`, `Not Inspected` |
| `fact_returns` | `days_to_return` | INTEGER | Days elapsed from `order_date` to `return_date` | `14` (`>= 0`) |
| `orphan_returns` | `return_id` | TEXT | Return ID of unmatched return record | `RET00485` (audit quarantine) |
| `orphan_returns` | `order_id` | TEXT | Unmatched order ID missing from `fact_orders` | `ORD99001` |
| `orphan_returns` | `return_date` | TEXT (DATE) | Date recorded on the orphan return | `2024-08-14` |
| `orphan_returns` | `return_qty` | INTEGER | Units listed on the orphan return | `1` |
| `orphan_returns` | `refund_amount` | REAL | Refund amount listed on the orphan return | `1450.25` |
| `orphan_returns` | `return_reason` | TEXT | Stated reason on the orphan return | `Defective Item` |
| `orphan_returns` | `return_status` | TEXT | Status of the orphan return | `Pending Audit` |
| `orphan_returns` | `condition_received` | TEXT | Condition note on the orphan return | `Opened - Good` |
| `orphan_returns` | `issue_note` | TEXT | Audit explanation for quarantine | `Return without matching order_id in fact_orders` |


---

## Section: Star Schema Data Model

# Star Schema Data Model

## Overview
The cleaned dataset in `data/clean/` follows a star schema with two fact tables (`fact_orders` and `fact_returns`) sharing conformed dimensions (`dim_date`, `dim_customers`, `dim_products`), plus `dim_reason` for return-reason analysis. Any return rows whose `order_id` does not match an order in `fact_orders` are stored separately in `orphan_returns.csv` and flagged in `data_quality_log.csv`.

## Entity-Relationship Diagram (Mermaid)

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_ORDERS : "date_key"
    DIM_DATE ||--o{ FACT_RETURNS : "date_key"
    DIM_CUSTOMERS ||--o{ FACT_ORDERS : "customer_id"
    DIM_CUSTOMERS ||--o{ FACT_RETURNS : "customer_id"
    DIM_PRODUCTS ||--o{ FACT_ORDERS : "product_id"
    DIM_PRODUCTS ||--o{ FACT_RETURNS : "product_id"
    DIM_REASON ||--o{ FACT_RETURNS : "reason_id"
    FACT_ORDERS ||--o{ FACT_RETURNS : "order_id"

    DIM_DATE {
        int date_key PK
        text full_date
        int year
        int quarter
        int month
        text month_name
        text day_of_week
        int is_weekend
    }

    DIM_CUSTOMERS {
        text customer_id PK
        text customer_name
        text segment
        text region
        text city
        text signup_date
    }

    DIM_PRODUCTS {
        text product_id PK
        text product_name
        text category
        text sub_category
        real unit_price
        real unit_cost
    }

    DIM_REASON {
        text reason_id PK
        text return_reason
        text reason_group
    }

    FACT_ORDERS {
        text order_id PK
        int date_key FK
        text order_date
        text customer_id FK
        text product_id FK
        text region
        text payment_method
        int quantity
        real unit_price
        real discount_pct
        real gross_amount
        real discount_amount
        real net_amount
        text order_status
    }

    FACT_RETURNS {
        text return_id PK
        text order_id FK
        int date_key FK
        text return_date
        text customer_id FK
        text product_id FK
        text reason_id FK
        int return_qty
        real refund_amount
        text return_type
        text return_status
        text condition_received
        int days_to_return
    }
```

## How to Draw This in draw.io
1. Open [app.diagrams.net](https://app.diagrams.net) and create a blank diagram.
2. Enable **Entity Relation** shapes from the left panel (`+ More Shapes` -> `Software` -> `Entity Relation`).
3. Place `fact_orders` and `fact_returns` in the center of the canvas as larger table shapes.
4. Place the four dimension tables (`dim_date`, `dim_customers`, `dim_products`, `dim_reason`) around the two fact tables.
5. Connect each dimension primary key (`PK`) to its matching foreign key (`FK`) using one-to-many (`1..*`) crow's-foot connectors.
6. Connect `fact_orders.order_id` (`1`) to `fact_returns.order_id` (`*`) so partial and repeated returns on a single order are clearly shown.
7. Highlight primary keys in bold and export the diagram as PNG/SVG if embedding in reports.

## SQLite vs. Oracle SQL Differences
| Feature | SQLite (`sql/schema.sql`) | Oracle SQL (`sql/oracle_schema.sql`) |
|---|---|---|
| String Types | `TEXT` | `VARCHAR2(n)` |
| Integer & Numeric Types | `INTEGER`, `REAL` | `NUMBER(10)`, `NUMBER(12,2)` |
| Boolean Flags | `INTEGER CHECK (is_weekend IN (0, 1))` | `NUMBER(1) CHECK (is_weekend IN (0, 1))` |
| Date Columns | Stored as ISO `TEXT` (`YYYY-MM-DD`) | `DATE` type with `TO_DATE(..., 'YYYY-MM-DD')` |
| Foreign Key Enforcement | Requires `PRAGMA foreign_keys = ON;` per connection | Enforced by default |
| Views & Top-N | `LIMIT N` in queries | `FETCH FIRST N ROWS ONLY` (Oracle 12c+) |
| Null Replacement | `COALESCE(a, b)` | `NVL(a, b)` or `COALESCE(a, b)` |
| String/Date Formatting | `strftime('%Y-%m', order_date)` | `TO_CHAR(order_date, 'YYYY-MM')` |
| Month-over-Month Date Math | `date(...)` / `julianday(...)` | Direct subtraction `return_date - order_date` |


---

## Section: Power BI Model, DAX, and Report Guide

# Power BI Data Model, DAX Measures, and 3-Page Report Guide

## Part 1: Click-by-Click Data Loading and Star Schema Setup (P12)

### Step 1: Load Cleaned CSV Files
1. Open Power BI Desktop and click Home -> Get data -> Text/CSV.
2. Import each file from `data/clean/` one at a time:
   - `dim_date.csv`
   - `dim_customers.csv`
   - `dim_products.csv`
   - `dim_reason.csv`
   - `fact_orders.csv`
   - `fact_returns.csv`
3. In the preview window, click Transform Data to open Power Query Editor.
4. Check the column data types:
   - Set `dim_date[full_date]`, `fact_orders[order_date]`, `fact_returns[return_date]`, and `dim_customers[signup_date]` to Date.
   - Set `date_key`, `quantity`, `return_qty`, `days_to_return`, `year`, `quarter`, `month`, and `is_weekend` to Whole Number.
   - Set `unit_price`, `unit_cost`, `discount_pct`, `gross_amount`, `discount_amount`, `net_amount`, and `refund_amount` to Decimal Number.
5. Click Home -> Close & Apply.

### Step 2: Set Star Schema Relationships
1. Click the Model view icon on the left side panel.
2. Create or confirm these One-to-Many (`1:*`) relationships with Single cross-filter direction (from each dimension table to the fact tables):
   - `dim_date[date_key]` (1) -> `fact_orders[date_key]` (*)
   - `dim_date[date_key]` (1) -> `fact_returns[date_key]` (*)
   - `dim_customers[customer_id]` (1) -> `fact_orders[customer_id]` (*)
   - `dim_customers[customer_id]` (1) -> `fact_returns[customer_id]` (*)
   - `dim_products[product_id]` (1) -> `fact_orders[product_id]` (*)
   - `dim_products[product_id]` (1) -> `fact_returns[product_id]` (*)
   - `dim_reason[reason_id]` (1) -> `fact_returns[reason_id]` (*)
3. Leave `fact_orders[order_id]` -> `fact_returns[order_id]` inactive (or use `USERELATIONSHIP` inside a measure when needed) so filter paths stay unambiguous.
4. Hide foreign key columns inside the fact tables (`date_key`, `customer_id`, `product_id`, `reason_id`) from Report view so slicers always pull from dimension tables.

### Step 3: Mark the Date Table
1. Go to Data view (or stay in Model view) and click `dim_date`.
2. Open Table tools -> Mark as date table -> Mark as date table.
3. Select `full_date` as the Date column and click OK.
4. Select `dim_date[month_name]`, then go to Column tools -> Sort by column -> `month` so months appear in calendar order (Jan to Dec).

## Part 2: Core DAX Measures (P12)

Create a small measure table using Home -> Enter data (name it `_Measures`) and add these formulas:

```dax
Total Orders = DISTINCTCOUNT(fact_orders[order_id])
```
Counts the total number of unique orders placed.

```dax
Units Sold = SUM(fact_orders[quantity])
```
Adds up all product units ordered across every transaction.

```dax
Net Sales Amount = SUM(fact_orders[net_amount])
```
Sums net sales revenue after subtracting order discounts.

```dax
Total Returns = DISTINCTCOUNT(fact_returns[return_id])
```
Counts unique valid return events in the returns table.

```dax
Returned Orders = DISTINCTCOUNT(fact_returns[order_id])
```
Counts how many separate orders had at least one return.

```dax
Returned Units = SUM(fact_returns[return_qty])
```
Adds up all returned units, including partial and repeated returns.

```dax
Order Return Rate % = DIVIDE([Returned Orders], [Total Orders], 0)
```
Finds the share of orders that resulted in a return (format as Percentage).

```dax
Unit Return Rate % = DIVIDE([Returned Units], [Units Sold], 0)
```
Finds the share of sold units that came back (format as Percentage).

```dax
Total Refund Amount = SUM(fact_returns[refund_amount])
```
Sums the total INR amount refunded to customers.

```dax
Refund Rate % = DIVIDE([Total Refund Amount], [Net Sales Amount], 0)
```
Shows the percentage of net sales lost to refunds (format as Percentage).

```dax
Net Revenue After Refunds = [Net Sales Amount] - [Total Refund Amount]
```
Calculates remaining net revenue after deducting all refunds.

```dax
Avg Days to Return = AVERAGE(fact_returns[days_to_return])
```
Computes the average gap in days between order date and return date.

## Part 3: 3-Page Report Layout and Formatting Tips (P13)

### Page 1: Overview
- Slicers across the top or left: `dim_date[month_name]`, `dim_customers[region]`, `dim_products[category]`.
- KPI cards along the top row: `Total Orders`, `Order Return Rate %`, `Total Refund Amount`, `Refund Rate %`, and `Net Revenue After Refunds`.
- Line and clustered column chart showing the monthly trend (`dim_date[month_name]` on the X-axis, `Total Refund Amount` as bars, and `Order Return Rate %` as a line).
- Horizontal bar chart showing the top 5 return reasons (`dim_reason[return_reason]` vs `Total Refund Amount` and `Total Returns`).
- Donut chart breaking down `Return Type` (`Full` vs `Partial`) by `Total Returns`.

### Page 2: Region & Product
- Slicers: `dim_date[quarter]`, `dim_customers[segment]`, `dim_products[category]`.
- Clustered column chart comparing `dim_customers[region]` by `Total Refund Amount` and `Order Return Rate %`.
- Clustered bar chart comparing `dim_products[category]` by `Unit Return Rate %`.
- Table or matrix listing `dim_products[product_name]`, `Units Sold`, `Returned Units`, `Unit Return Rate %`, and `Total Refund Amount`, sorted by `Unit Return Rate %` descending with data bars enabled.

### Page 3: Returns & Discounts (with Drill-Through)
- Slicers: `dim_products[category]`, `dim_reason[reason_group]`, `fact_returns[return_status]`.
- Clustered column chart comparing discount bands (`0%`, `1%-10%`, `15%+`) against `Order Return Rate %` and `Refund Rate %`.
- Stacked bar chart showing `dim_reason[return_reason]` split by `fact_returns[condition_received]`.
- Detail table listing high-refund returns (`order_id`, `return_id`, `return_type`, `days_to_return`, `refund_amount`).
- Drill-through page (`Product Return Detail`): drop `dim_products[product_name]` into the Drill-through filter well so right-clicking any product on Page 2 opens its full return reasons, monthly trend, and individual return IDs.

### Formatting Tips for Readable Colors
1. Stick to three main colors: use slate blue (`#2563EB`) for sales and totals, teal (`#0F766E`) for general category comparisons, and muted crimson (`#B91C1C`) to call out return spikes and refund losses.
2. Keep strong contrast on text by using dark charcoal (`#1E293B`) labels on white or soft off-white (`#F8FAFC`) card backgrounds instead of bright colored fills.
3. Tone down gridlines to light gray dashed lines (`#CBD5E1`) and remove heavy box borders around charts.
4. Format currency consistently, display percentages with two decimal places (`0.00%`), and turn on data labels for bar charts so numbers are easy to read at a glance.


---

## Section: Excel Power Query and PivotTable Guide

# Excel Power Query, PivotTables, and Cross-Check Guide (P14)

## 1. Cleaning Raw Data with Excel Power Query

### Step 1: Import Raw CSVs
1. Open a blank Excel workbook and go to Data -> Get Data -> From File -> From Text/CSV.
2. Load `data/raw/dim_customers.csv`, `data/raw/dim_products.csv`, `data/raw/raw_orders.csv`, and `data/raw/raw_returns.csv`, clicking Transform Data on each file.

### Step 2: Apply Cleaning Rules in Power Query
1. Remove duplicate keys: in `raw_orders`, select `order_id` and click Home -> Remove Rows -> Remove Duplicates. Do the same on `return_id` in `raw_returns`.
2. Clean up text casing and spacing: select `region`, `category`, `return_reason`, `return_status`, and `payment_method`, then click Transform -> Format -> Trim followed by Transform -> Format -> Capitalize Each Word. Use Transform -> Replace Values to change blank `return_reason` cells to `Unspecified` and blank `condition_received` cells to `Not Inspected`.
3. Parse mixed date formats: select `order_date` and `return_date`, then choose Transform -> Data Type -> Using Locale -> Date (English - India / United Kingdom) so `DD/MM/YYYY`, `DD-MMM-YYYY`, and `YYYY-MM-DD` strings convert cleanly. Use Replace Errors if any invalid text remains.
4. Fix invalid numeric values in `raw_orders`: convert negative `quantity` values using `Number.Abs([quantity])`, replace blank `discount_pct` cells with `0`, and convert values greater than 1 by dividing by 100 (`if [discount_pct] > 1 then [discount_pct] / 100 else if [discount_pct] < 0 then 0 else [discount_pct]`). Merge with `dim_products` on `product_id` to replace `unit_price <= 0`, and merge with `dim_customers` on `customer_id` to fill blank `region` cells.
5. Separate orphan returns instead of deleting them: in `raw_returns`, click Home -> Merge Queries -> Merge Queries as New against cleaned `raw_orders` on `order_id` using a Left Anti join, and save that query as `orphan_returns`. For the main returns query, use an Inner join on `order_id`, cap `return_qty` at `quantity`, adjust `return_date < order_date` to `Date.AddDays([order_date], 3)`, and recalculate invalid `refund_amount` values as `[return_qty] * [unit_price] * (1 - [discount_pct])`.
6. Click Close & Load To..., choose Only Create Connection, and check Add this data to the Data Model.

## 2. PivotTables for the 5 Business Questions

Create a sheet called `Pivot_Analysis` and build five PivotTables from the Data Model:

1. Monthly trend pivot: put `month` in Rows, and add `Count of order_id`, `Count of return_id`, `Sum of net_amount`, and `Sum of refund_amount` in Values.
2. Category and product pivot: put `category` and `product_name` in Rows, add `Sum of quantity`, `Sum of return_qty`, and `Sum of refund_amount` in Values, plus a calculated field `Unit Return Rate = return_qty / quantity`.
3. Regional breakdown pivot: put `region` in Rows, and add `Count of order_id`, `Sum of net_amount`, `Sum of refund_amount`, and `Average of days_to_return` in Values.
4. Top 5 return reasons pivot: put `return_reason` in Rows, add `Count of return_id` and `Sum of refund_amount` in Values, and apply Value Filters -> Top 5 by Sum of refund_amount.
5. Discount band and return type pivot: put `discount_band` (or `return_type`) in Rows, with `Count of order_id`, `Count of return_id`, and `Sum of refund_amount` in Values.

## 3. Dashboard Sheet with Slicers

1. Add a new sheet named `Dashboard`.
2. Put 4 summary KPI cells at the top linked directly to your PivotTable totals (`Total Orders`, `Order Return Rate %`, `Total Refund Amount`, and `Refund Rate %`).
3. Insert PivotCharts from Pivots 1 to 4 onto `Dashboard` (a combo/line chart for monthly trends and bar charts for category, region, and top 5 reasons).
4. Click any PivotChart, go to PivotChart Analyze -> Insert Slicer, and select `region`, `category`, `month_name`, and `return_reason`.
5. Right-click each slicer, choose Report Connections, and check all five PivotTables so every slicer updates the whole dashboard at once.

## 4. Formulas to Cross-Check Totals

Add a `Reconciliation` sheet with these formulas to confirm Excel totals match the CSVs in `data/clean/`:

| Check | Excel Formula | What It Verifies |
|---|---|---|
| Total Clean Orders | `=COUNTA(fact_orders[order_id])` | Confirms no extra or missing order rows |
| Total Clean Net Sales | `=SUM(fact_orders[net_amount])` | Cross-checks Python and SQL net revenue |
| Total Clean Refunds | `=SUM(fact_returns[refund_amount])` | Cross-checks Python and SQL refund total |
| Category Refund Cross-Check | `=SUMIFS(fact_returns[refund_amount], fact_returns[product_id], ...)` | Verifies category PivotTable sums match clean rows |
| Orphan Return Count | `=COUNTA(orphan_returns[return_id])` | Confirms orphan count matches `data_quality_log.csv` |
| Order vs Pivot Difference | `=ABS(B2 - GETPIVOTDATA("Sum of net_amount", Pivot_Analysis!$A$3))` | Must equal `0.00` (zero mismatch) |


---

## Section: Final Project Report

# Final Project Report: Product Returns and Refund Analysis

Student: Akanksha Prajapati (Roll No. 2500320100118)  
Course: B.Tech 2nd Year (Data Analytics)

## 1. Abstract
This project studies product returns and refund losses across a full year (2024) of online retail transactions using Python, SQLite/Oracle SQL, Excel, and Power BI. Starting from raw CSV tables with injected data flaws (duplicates, mixed date formats, negative numbers, missing fields, and orphan returns), the pipeline cleans and organizes the data into a star schema without silently dropping records. Out of 2,400 valid orders (INR 6,606,364.90 net sales), 514 orders (21.42%) resulted in 538 return events totaling INR 1,371,941.45 in refunds (a 20.77% refund rate). Wrong Size (26.84% of total refund value) and Apparel (28.94% unit return rate) turned out to be the biggest avoidable drivers of refund loss.

## 2. Problem
E-commerce profit drops fast when customers return items for full or partial refunds. In many retail setups, order exports and return logs come from separate files filled with formatting mistakes, duplicate IDs, invalid numbers, and unmatched return rows. Without linking returns back to products, regions, discounts, and return reasons, teams cannot see where money is leaking or confirm whether totals match across Python, SQL, Excel, and Power BI.

## 3. Data and Cleaning
The raw folder (`data/raw/`) holds four source files: `dim_customers.csv` (400 rows), `dim_products.csv` (40 rows), `raw_orders.csv` (2,418 rows including duplicates), and `raw_returns.csv` (560 rows including duplicates and orphan returns). Every cleaning step is tracked in `reports/data_quality_log.csv`:

| Issue | Rule Applied | Rows Affected |
|---|---|---:|
| Inconsistent whitespace and casing in `dim_customers.region` | Trimmed spaces and applied title case to customer region names | 16 |
| Inconsistent whitespace and casing in `dim_products.category` | Trimmed spaces and applied title case to product categories | 6 |
| Duplicate `order_id` rows in `raw_orders` | Kept first occurrence per `order_id` and removed exact duplicate order records | 18 |
| Mixed date formats in `raw_orders.order_date` | Parsed `DD/MM/YYYY`, `DD-MMM-YYYY`, and `YYYY/MM/DD` dates into ISO `YYYY-MM-DD` | 211 |
| Missing `region` values in `raw_orders` | Backfilled blank order region from matching `customer_id` in `dim_customers` | 25 |
| Inconsistent casing or spaces in `raw_orders` `region` and `payment_method` | Trimmed whitespace and standardized casing for `region` and `payment_method` | 70 |
| Negative or zero `quantity` in `raw_orders` | Converted negative order quantities to positive integers using absolute value | 14 |
| Negative or zero `unit_price` in `raw_orders` | Replaced invalid order `unit_price` with catalog price from `dim_products` | 10 |
| Missing `discount_pct` values in `raw_orders` | Replaced blank `discount_pct` entries with `0.0` | 30 |
| Out-of-range `discount_pct` (`<0` or `>1`) in `raw_orders` | Scaled percentage-format values `>1` by 100 and clamped negative values to `0.0` | 22 |
| Duplicate `return_id` rows in `raw_returns` | Kept first occurrence per `return_id` and removed exact duplicate return records | 10 |
| Mixed date formats in `raw_returns.return_date` | Parsed `DD/MM/YYYY`, `DD-MMM-YYYY`, and `YYYY/MM/DD` return dates into ISO `YYYY-MM-DD` | 30 |
| Missing `return_reason` in `raw_returns` | Filled blank `return_reason` with `Unspecified` | 18 |
| Missing `condition_received` in `raw_returns` | Filled blank `condition_received` with `Not Inspected` | 20 |
| Inconsistent casing or spaces in `raw_returns` text fields | Trimmed whitespace and standardized casing for `return_reason` and `return_status` | 40 |
| Orphan return rows without matching `order_id` | Quarantined unmatched returns into `orphan_returns.csv` without silent deletion | 12 |
| Return date earlier than order date in `raw_returns` | Adjusted `return_date` to `order_date + 3 days` when `return_date` preceded `order_date` | 10 |
| Returned quantity greater than ordered quantity | Capped `return_qty` at the matching order quantity | 8 |
| Negative or excessive `refund_amount` in `raw_returns` | Recomputed invalid `refund_amount` as `return_qty * net_unit_price` | 20 |

## 4. Design
The cleaned tables follow a star schema saved in `data/clean/` and loaded into SQLite (`sql/schema.sql`), alongside an Oracle SQL version (`sql/oracle_schema.sql`):
- Fact tables: `fact_orders` (`order_id` PK) and `fact_returns` (`return_id` PK, linked to `fact_orders.order_id`).
- Dimension tables: `dim_date` (`date_key` PK), `dim_customers` (`customer_id` PK), `dim_products` (`product_id` PK), and `dim_reason` (`reason_id` PK).
- Audit table: `orphan_returns` holds the 12 return rows that had no matching `order_id`.

## 5. Implementation
1. Python scripts: `scripts/generate_data.py` builds repeatable raw CSVs (`seed = 42`), `scripts/clean_data.py` cleans the data and writes `data_quality_log.csv`, `scripts/load_and_query.py` creates `data/returns_analysis.db` and exports 7 query CSVs, and `scripts/analyze.py` writes `reports/kpis.json` plus 4 PNG charts (`monthly_trend.png`, `by_region.png`, `by_category.png`, `problem_area.png`).
2. SQL analytics: `sql/queries.sql` and `sql/oracle_queries.sql` use `JOIN`, `GROUP BY`, `CASE` tiers, and a `LAG` window function for month-over-month refund comparisons.
3. Notebook and dashboards: `notebooks/returns_analysis.ipynb` walks through the analysis step by step, `app/streamlit_app.py` provides 4 KPI tiles, 3 charts, and 4 sidebar filters, and `docs/powerbi_guide.md` plus `docs/excel_guide.md` cover the Power BI and Excel builds.

## 6. Results

### Headline KPIs
| Metric | Verified Value |
|---|---:|
| Total Orders | 2,400 |
| Returned Orders | 514 |
| Valid Return Events | 538 |
| Units Sold | 3,942 |
| Returned Units | 786 |
| Order Return Rate (%) | 21.42% |
| Unit Return Rate (%) | 19.94% |
| Gross Sales Amount | INR 7,107,208.00 |
| Net Sales Amount | INR 6,606,364.90 |
| Total Refund Amount | INR 1,371,941.45 |
| Net Revenue After Refunds | INR 5,234,423.45 |
| Refund Rate (% of Net Sales) | 20.77% |
| Average Days to Return | 12.69 days |

### Category Return Breakdown
| Category | Units Sold | Returned Units | Unit Return Rate (%) | Net Sales (INR) | Total Refund (INR) | Refund Rate (%) |
|---|---:|---:|---:|---:|---:|---:|
| Apparel | 736 | 213 | 28.94% | 1,236,303.75 | 379,503.75 | 30.70% |
| Footwear | 795 | 192 | 24.15% | 1,419,983.40 | 342,389.10 | 24.11% |
| Home & Kitchen | 837 | 175 | 20.91% | 1,342,425.70 | 255,148.65 | 19.01% |
| Electronics | 711 | 114 | 16.03% | 1,645,115.15 | 274,219.95 | 16.67% |
| Accessories | 863 | 92 | 10.66% | 962,536.90 | 120,680.00 | 12.54% |

### Regional Breakdown
| Region | Total Orders | Returned Orders | Order Return Rate (%) | Net Sales (INR) | Total Refund (INR) | Refund Rate (%) |
|---|---:|---:|---:|---:|---:|---:|
| West | 687 | 159 | 23.14% | 1,868,874.75 | 453,477.50 | 24.26% |
| South | 628 | 133 | 21.18% | 1,754,202.20 | 367,771.35 | 20.97% |
| East | 550 | 127 | 23.09% | 1,545,441.20 | 293,984.95 | 19.02% |
| North | 535 | 95 | 17.76% | 1,437,846.75 | 256,707.65 | 17.85% |

### Top 5 Return Reasons
| Return Reason | Reason Group | Return Count | Returned Units | Total Refund (INR) | Share of Refunds (%) |
|---|---|---:|---:|---:|---:|
| Wrong Size | Fit & Sizing | 130 | 196 | 368,180.90 | 26.84% |
| Damaged in Transit | Logistics | 80 | 121 | 224,108.00 | 16.34% |
| Changed Mind | Customer Preference | 80 | 111 | 173,532.60 | 12.65% |
| Not as Described | Catalog Accuracy | 64 | 84 | 134,528.20 | 9.81% |
| Defective Item | Product Quality | 63 | 94 | 170,335.25 | 12.42% |

### Top 5 High-Return Products (Verified Sample)
| Product ID | Product Name | Category | Units Sold | Returned Units | Unit Return Rate (%) | Total Refund (INR) |
|---|---|---|---:|---:|---:|---:|
| P015 | Tailored Formal Blazer | Apparel | 81 | 32 | 39.51% | 120,169.95 |
| P009 | Slim Fit Cotton Shirt | Apparel | 96 | 36 | 37.50% | 39,387.15 |
| P027 | Ceramic Coffee Mug Set | Home & Kitchen | 91 | 34 | 37.36% | 22,298.10 |
| P012 | Floral Summer Dress | Apparel | 86 | 30 | 34.88% | 59,153.10 |
| P018 | Canvas Everyday Sneakers | Footwear | 102 | 34 | 33.33% | 51,487.80 |

### Discount Band and Return-Type Audit
| Segment / Category | Count | Units | Total Refund (INR) | Return / Refund Metric |
|---|---:|---:|---:|---|
| High Discount (`15%+`) | 592 orders | - | 354,573.90 | 26.86% order return rate (25.04% refund rate) |
| Low Discount (`1%-10%`) | 866 orders | - | 445,744.95 | 17.67% order return rate (18.22% refund rate) |
| No Discount (`0%`) | 942 orders | - | 571,622.60 | 21.44% order return rate (20.84% refund rate) |
| Full Returns | 431 events | 660 | 1,129,553.95 | Matched single/complete return events |
| Partial Returns | 107 events | 126 | 242,387.50 | Partial quantity returned from multi-unit orders |
| Repeated-Return Orders | 24 orders | 52 | 92,070.70 | Orders with more than one return event |
| Orphan Returns | 12 rows | 12 | 17,293.09 | Saved in `orphan_returns.csv` |

## 7. Insights and Recommendations
1. Improve sizing guides for Apparel and Footwear. Wrong Size caused 130 returns and INR 368,180.90 in refunds (26.84% of all refund money), pushing Apparel (28.94%) and Footwear (24.15%) far above Accessories (10.66%). Adding clear garment measurements and fit notes on items like Tailored Formal Blazer (39.51%) and Slim Fit Cotton Shirt (37.50%) directly targets the biggest source of loss.
2. Strengthen packaging and courier checks in West. Damaged in Transit accounted for 80 returns and INR 224,108.00 (16.34%), hitting fragile products such as Ceramic Coffee Mug Set (37.36% unit return rate). Reviewing courier handling in the West region (INR 453,477.50 refunds, 24.26% refund rate) and using better protective wrapping can cut transit damage.
3. Adjust high-discount return rules and block orphan logs at intake. Orders with 15%+ discounts had a 26.86% return rate (peaking in October at 25.18% overall return rate and INR 189,166.95 refunded), compared to 17.67% for 1% to 10% discounts. Encouraging size exchanges instead of cash refunds on heavy-discount orders and checking `order_id` before logging a return will stop the 12 orphan returns (INR 17,293.09) seen in the raw data.

## 8. Testing
Automated checks in `tests/test_pipeline.py` verified primary keys, missing values, numeric ranges, Python-vs-SQL totals, foreign keys, and special return cases (`reports/test_results.csv`):

| Test ID | Check Description | Status | Result Details |
|---|---|---|---|
| T01 | No duplicate primary keys across dimension and fact tables | PASS | Duplicate count sum = 0 |
| T02 | No missing required fields in `fact_orders` and `fact_returns` | PASS | Missing cells: orders=0, returns=0 |
| T03 | Valid value ranges for quantities, prices, discounts, refunds, and return days | PASS | Out-of-range cell count = 0 |
| T04 | Python totals equal SQLite SQL totals | PASS | NetSales py=6606364.9 sql=6606364.9; Refund py=1371941.45 sql=1371941.45 |
| T05 | Every fact row has matching dimension and parent order rows | PASS | Unmatched FK references = 0 |
| T06 | Orphan returns reported, partial returns and repeated returns covered | PASS | Orphans=12 (logged=12), Partial=107, RepeatedOrders=24 |

## 9. Limitations
- Because the dataset is synthetic (`seed = 42`), seasonal patterns and return rates reflect simulated store behavior rather than a live company database.
- The 12 orphan return rows have no matching `order_id`, so they are kept out of category, region, and order-level return rate percentages and tracked separately in `orphan_returns.csv`.
- Power BI (`.pbix`) and Excel workbook dashboards are written as step-by-step guides (`docs/powerbi_guide.md` and `docs/excel_guide.md`) since desktop `.pbix` and `.xlsx` layouts are built manually in their GUI apps.

## 10. Conclusion
The pipeline turns messy order and return CSV exports into a clean star schema across Python, SQLite, and Oracle SQL views. Across 2,400 orders, 21.42% had a return and 20.77% of net sales (INR 1,371,941.45) was refunded, with Wrong Size, Damaged in Transit, Apparel, the West region, and 15%+ discounted orders standing out as the main problem areas. All 6 automated tests passed with exact matching totals between Python and SQL.

## 11. References
1. Project data dictionary and star-schema notes (`docs/data_dictionary.md`, `docs/data_model.md`).
2. SQLite and Oracle SQL reference docs for `CHECK` constraints, `NVL`/`COALESCE`, and `LAG()`.
3. Pandas, Matplotlib, and Streamlit documentation.


---

## Section: SQL Scripts


### SQLite Schema (sql/schema.sql)

```sql
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS orphan_returns;
DROP TABLE IF EXISTS fact_returns;
DROP TABLE IF EXISTS fact_orders;
DROP TABLE IF EXISTS dim_reason;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_customers;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date TEXT NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name TEXT NOT NULL,
    day_of_week TEXT NOT NULL,
    is_weekend INTEGER NOT NULL CHECK (is_weekend IN (0, 1))
);

CREATE TABLE dim_customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    segment TEXT NOT NULL,
    region TEXT NOT NULL,
    city TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE dim_products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    sub_category TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    unit_cost REAL NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE dim_reason (
    reason_id TEXT PRIMARY KEY,
    return_reason TEXT NOT NULL UNIQUE,
    reason_group TEXT NOT NULL
);

CREATE TABLE fact_orders (
    order_id TEXT PRIMARY KEY,
    date_key INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    region TEXT NOT NULL,
    payment_method TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    discount_pct REAL NOT NULL CHECK (discount_pct >= 0 AND discount_pct <= 1),
    gross_amount REAL NOT NULL CHECK (gross_amount >= 0),
    discount_amount REAL NOT NULL CHECK (discount_amount >= 0),
    net_amount REAL NOT NULL CHECK (net_amount >= 0),
    order_status TEXT NOT NULL,
    FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products (product_id)
);

CREATE TABLE fact_returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    date_key INTEGER NOT NULL,
    return_date TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    reason_id TEXT NOT NULL,
    return_qty INTEGER NOT NULL CHECK (return_qty > 0),
    refund_amount REAL NOT NULL CHECK (refund_amount >= 0),
    return_type TEXT NOT NULL CHECK (return_type IN ('Full', 'Partial')),
    return_status TEXT NOT NULL,
    condition_received TEXT NOT NULL,
    days_to_return INTEGER NOT NULL CHECK (days_to_return >= 0),
    FOREIGN KEY (order_id) REFERENCES fact_orders (order_id),
    FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products (product_id),
    FOREIGN KEY (reason_id) REFERENCES dim_reason (reason_id)
);

CREATE TABLE orphan_returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    return_date TEXT NOT NULL,
    return_qty INTEGER NOT NULL,
    refund_amount REAL NOT NULL,
    return_reason TEXT NOT NULL,
    return_status TEXT NOT NULL,
    condition_received TEXT NOT NULL,
    issue_note TEXT NOT NULL
);
```


### SQLite Queries (sql/queries.sql)

```sql
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
),
monthly_stats AS (
    SELECT
        d.year,
        d.month,
        d.month_name,
        COUNT(o.order_id) AS total_orders,
        SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
        SUM(o.quantity) AS units_sold,
        SUM(COALESCE(r.returned_units, 0)) AS returned_units,
        ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
        ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount
    FROM fact_orders o
    JOIN dim_date d ON o.date_key = d.date_key
    LEFT JOIN order_returns r ON o.order_id = r.order_id
    GROUP BY d.year, d.month, d.month_name
)
SELECT
    year,
    month,
    month_name,
    total_orders,
    returned_orders,
    ROUND(returned_orders * 100.0 / total_orders, 2) AS order_return_rate_pct,
    units_sold,
    returned_units,
    ROUND(returned_units * 100.0 / units_sold, 2) AS unit_return_rate_pct,
    net_sales_amount,
    total_refund_amount,
    ROUND(total_refund_amount * 100.0 / net_sales_amount, 2) AS refund_rate_pct,
    LAG(total_refund_amount) OVER (ORDER BY year, month) AS prev_month_refund,
    ROUND(total_refund_amount - COALESCE(LAG(total_refund_amount) OVER (ORDER BY year, month), total_refund_amount), 2) AS mom_refund_change
FROM monthly_stats
ORDER BY year, month;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    SUM(o.quantity) AS units_sold,
    SUM(COALESCE(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.category
ORDER BY unit_return_rate_pct DESC;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.product_id,
    p.product_name,
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(o.quantity) AS units_sold,
    SUM(COALESCE(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    CASE
        WHEN SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity) >= 25.0 THEN 'High Risk'
        WHEN SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity) >= 15.0 THEN 'Moderate Risk'
        ELSE 'Low Risk'
    END AS return_risk_tier
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY unit_return_rate_pct DESC, total_refund_amount DESC;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund,
        AVG(days_to_return) AS avg_days
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    o.region,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct,
    ROUND(AVG(r.avg_days), 2) AS avg_days_to_return
FROM fact_orders o
JOIN dim_customers c ON o.customer_id = c.customer_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY o.region
ORDER BY total_refund_amount DESC;

SELECT
    dr.return_reason,
    dr.reason_group,
    COUNT(fr.return_id) AS return_count,
    SUM(fr.return_qty) AS returned_units,
    ROUND(SUM(fr.refund_amount), 2) AS total_refund_amount,
    ROUND(SUM(fr.refund_amount) * 100.0 / (SELECT SUM(refund_amount) FROM fact_returns), 2) AS refund_share_pct
FROM fact_returns fr
JOIN dim_reason dr ON fr.reason_id = dr.reason_id
GROUP BY dr.return_reason, dr.reason_group
ORDER BY return_count DESC, total_refund_amount DESC
LIMIT 5;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    CASE
        WHEN o.discount_pct = 0 THEN 'No Discount (0%)'
        WHEN o.discount_pct <= 0.10 THEN 'Low Discount (1%-10%)'
        ELSE 'High Discount (15%+)'
    END AS discount_band,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct
FROM fact_orders o
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY discount_band
ORDER BY order_return_rate_pct DESC;

SELECT
    return_type AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM fact_returns
GROUP BY return_type
UNION ALL
SELECT
    'Repeated-Return Orders' AS audit_category,
    COUNT(*) AS record_count,
    SUM(total_units) AS total_units,
    ROUND(SUM(total_refund), 2) AS total_refund_amount
FROM (
    SELECT order_id, SUM(return_qty) AS total_units, SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
UNION ALL
SELECT
    'Orphan Returns (No Matching Order)' AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM orphan_returns;
```


### Oracle Schema and Views (sql/oracle_schema.sql)

```sql
CREATE TABLE dim_date (
    date_key NUMBER(8) PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year NUMBER(4) NOT NULL,
    quarter NUMBER(1) NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month NUMBER(2) NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name VARCHAR2(10) NOT NULL,
    day_of_week VARCHAR2(15) NOT NULL,
    is_weekend NUMBER(1) NOT NULL CHECK (is_weekend IN (0, 1))
);

CREATE TABLE dim_customers (
    customer_id VARCHAR2(20) PRIMARY KEY,
    customer_name VARCHAR2(100) NOT NULL,
    segment VARCHAR2(30) NOT NULL,
    region VARCHAR2(30) NOT NULL,
    city VARCHAR2(50) NOT NULL,
    signup_date DATE NOT NULL
);

CREATE TABLE dim_products (
    product_id VARCHAR2(20) PRIMARY KEY,
    product_name VARCHAR2(120) NOT NULL,
    category VARCHAR2(50) NOT NULL,
    sub_category VARCHAR2(50) NOT NULL,
    unit_price NUMBER(10, 2) NOT NULL CHECK (unit_price > 0),
    unit_cost NUMBER(10, 2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE dim_reason (
    reason_id VARCHAR2(20) PRIMARY KEY,
    return_reason VARCHAR2(80) NOT NULL UNIQUE,
    reason_group VARCHAR2(50) NOT NULL
);

CREATE TABLE fact_orders (
    order_id VARCHAR2(20) PRIMARY KEY,
    date_key NUMBER(8) NOT NULL,
    order_date DATE NOT NULL,
    customer_id VARCHAR2(20) NOT NULL,
    product_id VARCHAR2(20) NOT NULL,
    region VARCHAR2(30) NOT NULL,
    payment_method VARCHAR2(30) NOT NULL,
    quantity NUMBER(6) NOT NULL CHECK (quantity > 0),
    unit_price NUMBER(10, 2) NOT NULL CHECK (unit_price > 0),
    discount_pct NUMBER(5, 4) NOT NULL CHECK (discount_pct >= 0 AND discount_pct <= 1),
    gross_amount NUMBER(12, 2) NOT NULL CHECK (gross_amount >= 0),
    discount_amount NUMBER(12, 2) NOT NULL CHECK (discount_amount >= 0),
    net_amount NUMBER(12, 2) NOT NULL CHECK (net_amount >= 0),
    order_status VARCHAR2(30) NOT NULL,
    CONSTRAINT fk_orders_date FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    CONSTRAINT fk_orders_cust FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    CONSTRAINT fk_orders_prod FOREIGN KEY (product_id) REFERENCES dim_products (product_id)
);

CREATE TABLE fact_returns (
    return_id VARCHAR2(20) PRIMARY KEY,
    order_id VARCHAR2(20) NOT NULL,
    date_key NUMBER(8) NOT NULL,
    return_date DATE NOT NULL,
    customer_id VARCHAR2(20) NOT NULL,
    product_id VARCHAR2(20) NOT NULL,
    reason_id VARCHAR2(20) NOT NULL,
    return_qty NUMBER(6) NOT NULL CHECK (return_qty > 0),
    refund_amount NUMBER(12, 2) NOT NULL CHECK (refund_amount >= 0),
    return_type VARCHAR2(15) NOT NULL CHECK (return_type IN ('Full', 'Partial')),
    return_status VARCHAR2(30) NOT NULL,
    condition_received VARCHAR2(40) NOT NULL,
    days_to_return NUMBER(5) NOT NULL CHECK (days_to_return >= 0),
    CONSTRAINT fk_returns_order FOREIGN KEY (order_id) REFERENCES fact_orders (order_id),
    CONSTRAINT fk_returns_date FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    CONSTRAINT fk_returns_cust FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    CONSTRAINT fk_returns_prod FOREIGN KEY (product_id) REFERENCES dim_products (product_id),
    CONSTRAINT fk_returns_reason FOREIGN KEY (reason_id) REFERENCES dim_reason (reason_id)
);

CREATE TABLE orphan_returns (
    return_id VARCHAR2(20) PRIMARY KEY,
    order_id VARCHAR2(20) NOT NULL,
    return_date DATE NOT NULL,
    return_qty NUMBER(6) NOT NULL,
    refund_amount NUMBER(12, 2) NOT NULL,
    return_reason VARCHAR2(80) NOT NULL,
    return_status VARCHAR2(30) NOT NULL,
    condition_received VARCHAR2(40) NOT NULL,
    issue_note VARCHAR2(150) NOT NULL
);

CREATE OR REPLACE VIEW vw_category_return_summary AS
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    SUM(o.quantity) AS units_sold,
    SUM(NVL(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(NVL(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.category;

CREATE OR REPLACE VIEW vw_product_return_summary AS
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.product_id,
    p.product_name,
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(o.quantity) AS units_sold,
    SUM(NVL(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(NVL(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.product_id, p.product_name, p.category;
```


### Oracle Queries (sql/oracle_queries.sql)

```sql
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
),
monthly_stats AS (
    SELECT
        d.year,
        d.month,
        d.month_name,
        COUNT(o.order_id) AS total_orders,
        SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
        SUM(o.quantity) AS units_sold,
        SUM(NVL(r.returned_units, 0)) AS returned_units,
        ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
        ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount
    FROM fact_orders o
    JOIN dim_date d ON o.date_key = d.date_key
    LEFT JOIN order_returns r ON o.order_id = r.order_id
    GROUP BY d.year, d.month, d.month_name
)
SELECT
    year,
    month,
    month_name,
    total_orders,
    returned_orders,
    ROUND(returned_orders * 100.0 / total_orders, 2) AS order_return_rate_pct,
    units_sold,
    returned_units,
    ROUND(returned_units * 100.0 / units_sold, 2) AS unit_return_rate_pct,
    net_sales_amount,
    total_refund_amount,
    ROUND(total_refund_amount * 100.0 / net_sales_amount, 2) AS refund_rate_pct,
    LAG(total_refund_amount) OVER (ORDER BY year, month) AS prev_month_refund,
    ROUND(total_refund_amount - NVL(LAG(total_refund_amount) OVER (ORDER BY year, month), total_refund_amount), 2) AS mom_refund_change
FROM monthly_stats
ORDER BY year, month;

SELECT
    category,
    total_orders,
    returned_orders,
    order_return_rate_pct,
    units_sold,
    returned_units,
    unit_return_rate_pct,
    net_sales_amount,
    total_refund_amount,
    ROUND(total_refund_amount * 100.0 / net_sales_amount, 2) AS refund_rate_pct
FROM vw_category_return_summary
ORDER BY unit_return_rate_pct DESC;

SELECT
    product_id,
    product_name,
    category,
    total_orders,
    units_sold,
    returned_units,
    unit_return_rate_pct,
    net_sales_amount,
    total_refund_amount,
    CASE
        WHEN unit_return_rate_pct >= 25.0 THEN 'High Risk'
        WHEN unit_return_rate_pct >= 15.0 THEN 'Moderate Risk'
        ELSE 'Low Risk'
    END AS return_risk_tier
FROM vw_product_return_summary
ORDER BY unit_return_rate_pct DESC, total_refund_amount DESC;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund,
        AVG(days_to_return) AS avg_days
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    o.region,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(NVL(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct,
    ROUND(AVG(r.avg_days), 2) AS avg_days_to_return
FROM fact_orders o
JOIN dim_customers c ON o.customer_id = c.customer_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY o.region
ORDER BY total_refund_amount DESC;

SELECT
    dr.return_reason,
    dr.reason_group,
    COUNT(fr.return_id) AS return_count,
    SUM(fr.return_qty) AS returned_units,
    ROUND(SUM(fr.refund_amount), 2) AS total_refund_amount,
    ROUND(SUM(fr.refund_amount) * 100.0 / (SELECT SUM(refund_amount) FROM fact_returns), 2) AS refund_share_pct
FROM fact_returns fr
JOIN dim_reason dr ON fr.reason_id = dr.reason_id
GROUP BY dr.return_reason, dr.reason_group
ORDER BY return_count DESC, total_refund_amount DESC
FETCH FIRST 5 ROWS ONLY;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    CASE
        WHEN o.discount_pct = 0 THEN 'No Discount (0%)'
        WHEN o.discount_pct <= 0.10 THEN 'Low Discount (1%-10%)'
        ELSE 'High Discount (15%+)'
    END AS discount_band,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(NVL(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct
FROM fact_orders o
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY
    CASE
        WHEN o.discount_pct = 0 THEN 'No Discount (0%)'
        WHEN o.discount_pct <= 0.10 THEN 'Low Discount (1%-10%)'
        ELSE 'High Discount (15%+)'
    END
ORDER BY order_return_rate_pct DESC;

SELECT
    return_type AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM fact_returns
GROUP BY return_type
UNION ALL
SELECT
    'Repeated-Return Orders' AS audit_category,
    COUNT(*) AS record_count,
    SUM(total_units) AS total_units,
    ROUND(SUM(total_refund), 2) AS total_refund_amount
FROM (
    SELECT order_id, SUM(return_qty) AS total_units, SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
UNION ALL
SELECT
    'Orphan Returns (No Matching Order)' AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM orphan_returns;
```
