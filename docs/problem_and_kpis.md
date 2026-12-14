# Problem Statement, Objectives, and Business Questions

## Problem Statement

Online retail orders frequently come back as returns, which reduces net revenue and adds extra shipping and handling costs. Right now, raw order and return records sit in separate files with formatting mistakes, missing values, duplicate entries, and unmatched return rows, making it hard to see which products or regions are causing the biggest refund losses. This project builds a clean Python, SQL, Excel, and Power BI pipeline to track return rates, refund amounts, and top return reasons so the business can cut avoidable returns.

## Measurable Objectives

1. Clean 100% of raw order and return records using repeatable Python rules, fixing formatting, missing values, and invalid numbers while logging every affected row and quarantining all orphan returns without silently dropping data.
2. Build a normalized star-schema database in SQLite (with Oracle-ready DDL and queries) where Python KPI totals match SQL query totals within 0.01% and every fact row joins cleanly to a dimension row.
3. Calculate core return and refund KPIs—including overall return rate, unit return rate, refund rate, and top 5 return reasons—and manually verify return rates for 5 sample products.
4. Deliver an interactive Streamlit dashboard, a 3-page Power BI design, and an Excel workbook layout with charts and slicers that let stakeholders filter performance by region, category, month, and return reason.

## Five Business Questions

1. **Monthly Trend:** How do order volume, return rate, and total refund amount change month by month across the year?
2. **Category & Product Performance:** Which product categories and individual products have the highest return rates and refund losses?
3. **Regional Breakdown:** How do return rates and refund percentages compare across North, South, East, and West regions?
4. **Return Reasons:** What are the top 5 reasons customers return products, and how much refund value does each reason drive?
5. **Discounts, Partial Returns & Repeat Returns:** Are discounted orders returned more often than full-price orders, and what share of returns are partial versus repeated?

## KPI Definitions

| KPI | Formula | Purpose |
|---|---|---|
| Total Orders | Count of unique `order_id` in `fact_orders` | Measures overall order volume |
| Units Sold | Sum of `quantity` in `fact_orders` | Tracks total units shipped |
| Net Sales Amount | Sum of `net_amount` (`quantity * unit_price * (1 - discount_pct)`) | Measures revenue after discounts, before refunds |
| Total Returns | Count of unique `return_id` in `fact_returns` | Tracks valid matched return transactions |
| Returned Units | Sum of `return_qty` in `fact_returns` | Tracks units sent back (supports partial returns) |
| Order Return Rate (%) | `(Orders with at least one return / Total Orders) * 100` | Share of orders resulting in a return |
| Unit Return Rate (%) | `(Returned Units / Units Sold) * 100` | Share of sold units returned |
| Total Refund Amount | Sum of `refund_amount` in `fact_returns` | Direct revenue lost to customer refunds |
| Refund Rate (%) | `(Total Refund Amount / Net Sales Amount) * 100` | Percentage of net sales refunded |
| Avg Days to Return | Mean of `days_to_return` (`return_date - order_date`) | Measures how quickly customers initiate returns |
| Orphan Return Count | Count of rows in `orphan_returns` (no matching `order_id`) | Flags data-integrity gaps for audit |
