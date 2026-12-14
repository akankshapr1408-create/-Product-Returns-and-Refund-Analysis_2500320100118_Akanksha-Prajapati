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
