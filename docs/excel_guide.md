# Excel Power Query, PivotTables, and Cross-Check Guide (P14)

## 1. Cleaning Raw Data Using Excel Power Query

### Step 1: Load Raw CSVs into Power Query
1. Open a blank Excel workbook and go to **Data -> Get Data -> From File -> From Text/CSV**.
2. Import `data/raw/dim_customers.csv`, `data/raw/dim_products.csv`, `data/raw/raw_orders.csv`, and `data/raw/raw_returns.csv`, clicking **Transform Data** for each.

### Step 2: Clean Each Table in Power Query Editor
1. **Remove Duplicates:**
   - In `raw_orders`, select `order_id` -> **Home -> Remove Rows -> Remove Duplicates**.
   - In `raw_returns`, select `return_id` -> **Home -> Remove Rows -> Remove Duplicates**.
2. **Fix Text Casing and Spaces:**
   - Select text columns (`region`, `category`, `return_reason`, `return_status`, `payment_method`).
   - Go to **Transform -> Format -> Trim**, then **Transform -> Format -> Capitalize Each Word**.
   - Replace `""` or `null` in `return_reason` with `"Unspecified"` (**Transform -> Replace Values**) and blank `condition_received` with `"Not Inspected"`.
3. **Standardize Dates and Replace Errors:**
   - Select `order_date` / `return_date` -> **Transform -> Data Type -> Using Locale -> Date (English - India / United Kingdom)** so `DD/MM/YYYY`, `DD-MMM-YYYY`, and `YYYY-MM-DD` parse consistently.
   - Right-click date columns -> **Replace Errors** if needed after checking invalid strings.
4. **Fix Numeric Ranges:**
   - For `raw_orders`: add a custom column or transform `quantity` using `Number.Abs([quantity])`, replace `discount_pct` nulls with `0`, and convert values `> 1` by dividing by `100` (`if [discount_pct] > 1 then [discount_pct] / 100 else if [discount_pct] < 0 then 0 else [discount_pct]`).
   - Merge `raw_orders` with `dim_products` on `product_id` to replace any `unit_price <= 0` with catalog `unit_price`, and backfill blank `region` by merging with `dim_customers` on `customer_id`.
5. **Isolate Orphan Returns (Do Not Silently Drop):**
   - Select `raw_returns` -> **Home -> Merge Queries -> Merge Queries as New** against cleaned `raw_orders` on `order_id` using **Left Anti** join. Name the query `orphan_returns` so unmatched return rows are preserved for audit.
   - Filter matched `raw_returns` using an **Inner** join with `raw_orders` on `order_id`, cap `return_qty` at `quantity`, fix `return_date < order_date` to `Date.AddDays([order_date], 3)`, and recalculate invalid `refund_amount` as `[return_qty] * [unit_price] * (1 - [discount_pct])`.
6. Click **Close & Load To...** -> **Only Create Connection** and check **Add this data to the Data Model**.

---

## 2. PivotTables for the 5 Business Questions

Create a new sheet named `Pivot_Analysis` and insert PivotTables from the Data Model (or merged clean table):

1. **Pivot 1 (Monthly Trend):** Rows = `Month`, Values = `Count of order_id`, `Count of return_id`, `Sum of net_amount`, `Sum of refund_amount`.
2. **Pivot 2 (Category & Product Return Rate):** Rows = `category` -> `product_name`, Values = `Sum of quantity`, `Sum of return_qty`, `Sum of refund_amount`, plus Calculated Field `Unit Return Rate = return_qty / quantity`.
3. **Pivot 3 (Regional Breakdown):** Rows = `region`, Values = `Count of order_id`, `Sum of net_amount`, `Sum of refund_amount`, `Average of days_to_return`.
4. **Pivot 4 (Top 5 Return Reasons):** Rows = `return_reason`, Values = `Count of return_id`, `Sum of refund_amount` (apply **Value Filters -> Top 5 by Sum of refund_amount**).
5. **Pivot 5 (Discount Band & Return Type):** Rows = `discount_band` (or `return_type`), Values = `Count of order_id`, `Count of return_id`, `Sum of refund_amount`.

---

## 3. Dashboard Sheet with Slicers

1. Create a sheet named `Dashboard`.
2. Place 4 KPI summary cards at the top linked to Pivot totals (`Total Orders`, `Order Return Rate %`, `Total Refund Amount`, `Refund Rate %`).
3. Insert PivotCharts from Pivots 1–4 onto `Dashboard` (Line/Combo chart for Monthly Trend, Bar charts for Category, Region, and Top 5 Reasons).
4. Select any PivotChart -> **PivotChart Analyze -> Insert Slicer** -> check `region`, `category`, `month_name`, and `return_reason`.
5. Right-click each slicer -> **Report Connections** -> check all 5 PivotTables so every slicer updates all charts together.

---

## 4. Formulas to Cross-Check Totals

Use a `Reconciliation` sheet with these formulas to confirm Excel totals match `data/clean/` CSVs:

| Check | Excel Formula | What It Verifies |
|---|---|---|
| Total Clean Orders | `=COUNTA(fact_orders[order_id])` | Confirms no extra or missing order rows |
| Total Clean Net Sales | `=SUM(fact_orders[net_amount])` | Cross-checks Python and SQL net revenue |
| Total Clean Refunds | `=SUM(fact_returns[refund_amount])` | Cross-checks Python and SQL refund total |
| Category Refund Cross-Check | `=SUMIFS(fact_returns[refund_amount], fact_returns[product_id], ...)` | Verifies category PivotTable sums match raw clean rows |
| Orphan Return Count | `=COUNTA(orphan_returns[return_id])` | Confirms quarantined orphan count matches `data_quality_log.csv` |
| Order vs Pivot Difference | `=ABS(B2 - GETPIVOTDATA("Sum of net_amount", Pivot_Analysis!$A$3))` | Must equal `0.00` (zero discrepancy) |
