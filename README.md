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
