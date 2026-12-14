# Power BI Data Model, DAX Measures, and 3-Page Report Guide

## Part 1: Click-by-Click Data Loading & Star Schema Setup (P12)

### Step 1: Load Cleaned CSV Files
1. Open **Power BI Desktop** and select **Home -> Get data -> Text/CSV**.
2. Load each file from `data/clean/` one by one:
   - `dim_date.csv`
   - `dim_customers.csv`
   - `dim_products.csv`
   - `dim_reason.csv`
   - `fact_orders.csv`
   - `fact_returns.csv`
3. In the preview dialog, click **Transform Data** to open Power Query Editor.
4. Confirm column data types:
   - `dim_date[full_date]`, `fact_orders[order_date]`, `fact_returns[return_date]`, `dim_customers[signup_date]` -> **Date**
   - `date_key`, `quantity`, `return_qty`, `days_to_return`, `year`, `quarter`, `month`, `is_weekend` -> **Whole Number**
   - `unit_price`, `unit_cost`, `discount_pct`, `gross_amount`, `discount_amount`, `net_amount`, `refund_amount` -> **Decimal Number**
5. Click **Home -> Close & Apply**.

### Step 2: Set Star Schema Relationships
1. Click the **Model view** icon on the left sidebar.
2. Verify or create these **One-to-Many (`1:*`)** relationships with **Single** cross-filter direction (Dimension filters Fact):
   - `dim_date[date_key]` (1) -> `fact_orders[date_key]` (*)
   - `dim_date[date_key]` (1) -> `fact_returns[date_key]` (*)
   - `dim_customers[customer_id]` (1) -> `fact_orders[customer_id]` (*)
   - `dim_customers[customer_id]` (1) -> `fact_returns[customer_id]` (*)
   - `dim_products[product_id]` (1) -> `fact_orders[product_id]` (*)
   - `dim_products[product_id]` (1) -> `fact_returns[product_id]` (*)
   - `dim_reason[reason_id]` (1) -> `fact_returns[reason_id]` (*)
3. Keep `fact_orders[order_id]` -> `fact_returns[order_id]` **inactive** (or use `USERELATIONSHIP` when needed) to avoid ambiguous filter paths when dimensions already filter both fact tables.
4. Hide foreign key columns in **Report view** (`date_key`, `customer_id`, `product_id`, `reason_id` inside fact tables) so report users filter using dimension fields.

### Step 3: Mark the Date Table
1. Switch to **Data view** (or stay in **Model view**) and select `dim_date`.
2. Go to **Table tools -> Mark as date table -> Mark as date table**.
3. Choose `full_date` as the Date column and click **OK**.
4. Select `dim_date[month_name]` -> **Column tools -> Sort by column -> `month`** so months appear Jan through Dec instead of alphabetically.

---

## Part 2: Core DAX Measures (P12)

Create a blank measure table (`Home -> Enter data`, name it `_Measures`) and add these measures:

```dax
Total Orders = DISTINCTCOUNT(fact_orders[order_id])
```
Counts the total number of unique customer orders placed.

```dax
Units Sold = SUM(fact_orders[quantity])
```
Calculates total product units ordered across all transactions.

```dax
Net Sales Amount = SUM(fact_orders[net_amount])
```
Sums net sales revenue after subtracting order-level discounts.

```dax
Total Returns = DISTINCTCOUNT(fact_returns[return_id])
```
Counts unique valid return events recorded in the returns fact table.

```dax
Returned Orders = DISTINCTCOUNT(fact_returns[order_id])
```
Counts how many distinct orders experienced at least one return.

```dax
Returned Units = SUM(fact_returns[return_qty])
```
Sums total units sent back, including partial and repeated returns.

```dax
Order Return Rate % = DIVIDE([Returned Orders], [Total Orders], 0)
```
Measures the share of orders that resulted in at least one return (format as Percentage).

```dax
Unit Return Rate % = DIVIDE([Returned Units], [Units Sold], 0)
```
Measures the proportion of sold units that were returned (format as Percentage).

```dax
Total Refund Amount = SUM(fact_returns[refund_amount])
```
Sums the total INR value refunded to customers.

```dax
Refund Rate % = DIVIDE([Total Refund Amount], [Net Sales Amount], 0)
```
Calculates the percentage of net sales revenue lost to refunds (format as Percentage).

```dax
Net Revenue After Refunds = [Net Sales Amount] - [Total Refund Amount]
```
Shows remaining net revenue after deducting all issued refunds.

```dax
Avg Days to Return = AVERAGE(fact_returns[days_to_return])
```
Finds the average number of days between order date and return date.

---

## Part 3: 3-Page Report Layout & Formatting Tips (P13)

### Page 1: Overview
- **Slicers (Top or Left Panel):** `dim_date[month_name]`, `dim_customers[region]`, `dim_products[category]`
- **KPI Cards (Top Row):** `Total Orders`, `Order Return Rate %`, `Total Refund Amount`, `Refund Rate %`, `Net Revenue After Refunds`
- **Visual 1 (Line and Clustered Column Chart):** Monthly trend with `dim_date[month_name]` on X-axis, `Total Refund Amount` as columns, and `Order Return Rate %` as line.
- **Visual 2 (Horizontal Bar Chart):** Top 5 Return Reasons (`dim_reason[return_reason]` vs `Total Refund Amount` and `Total Returns`).
- **Visual 3 (Donut Chart):** `Return Type` (`Full` vs `Partial`) share of `Total Returns`.

### Page 2: Region & Product
- **Slicers:** `dim_date[quarter]`, `dim_customers[segment]`, `dim_products[category]`
- **Visual 1 (Clustered Column Chart):** `dim_customers[region]` vs `Total Refund Amount` and `Order Return Rate %`.
- **Visual 2 (Clustered Bar Chart):** `dim_products[category]` vs `Unit Return Rate %`.
- **Visual 3 (Matrix / Table):** `dim_products[product_name]`, `Units Sold`, `Returned Units`, `Unit Return Rate %`, `Total Refund Amount` (sorted descending by `Unit Return Rate %` with conditional data bars).

### Page 3: Returns & Discounts + Drill-Through
- **Slicers:** `dim_products[category]`, `dim_reason[reason_group]`, `fact_returns[return_status]`
- **Visual 1 (Clustered Column Chart):** Discount Band (calculated column on `fact_orders[discount_pct]`: `0%`, `1%-10%`, `15%+`) vs `Order Return Rate %` and `Refund Rate %`.
- **Visual 2 (Stacked Bar Chart):** `dim_reason[return_reason]` broken down by `fact_returns[condition_received]`.
- **Visual 3 (Table):** High-refund orders showing `order_id`, `return_id`, `return_type`, `days_to_return`, `refund_amount`.
- **Drill-Through Page (`Product Return Detail`):** Add `dim_products[product_name]` to the **Drill-through** well so right-clicking any product on Page 2 opens its full return breakdown (reasons, monthly refunds, and individual return IDs).

### Formatting Tips for Readable Colors
1. **Use a restrained 3-color palette:** Keep sales/neutral metrics in muted slate blue (`#2563EB`), positive/safe benchmarks in teal (`#0F766E`), and return/refund risk highlights in muted crimson (`#B91C1C`).
2. **Maintain high text contrast:** Use dark charcoal (`#1E293B`) text on white or very light gray (`#F8FAFC`) card backgrounds; avoid bright neon backgrounds.
3. **Keep gridlines subtle:** Set Y-axis/X-axis gridlines to light gray dashed lines (`#CBD5E1`) and turn off redundant chart borders.
4. **Apply consistent number formatting:** Show currency with 0 or 2 decimals, percentages to 2 decimal places (`0.00%`), and add clear titles plus data labels on bars so readers do not need to guess values.
