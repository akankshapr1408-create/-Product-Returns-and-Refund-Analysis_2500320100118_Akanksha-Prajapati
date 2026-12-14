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
