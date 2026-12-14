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
