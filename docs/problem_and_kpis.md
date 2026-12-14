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
