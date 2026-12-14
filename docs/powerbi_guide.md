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
