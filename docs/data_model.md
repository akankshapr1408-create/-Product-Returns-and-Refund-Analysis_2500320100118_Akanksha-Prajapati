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
