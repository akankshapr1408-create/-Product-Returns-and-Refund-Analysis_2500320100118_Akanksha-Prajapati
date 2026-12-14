PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS orphan_returns;
DROP TABLE IF EXISTS fact_returns;
DROP TABLE IF EXISTS fact_orders;
DROP TABLE IF EXISTS dim_reason;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_customers;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date TEXT NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name TEXT NOT NULL,
    day_of_week TEXT NOT NULL,
    is_weekend INTEGER NOT NULL CHECK (is_weekend IN (0, 1))
);

CREATE TABLE dim_customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    segment TEXT NOT NULL,
    region TEXT NOT NULL,
    city TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE dim_products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    sub_category TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    unit_cost REAL NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE dim_reason (
    reason_id TEXT PRIMARY KEY,
    return_reason TEXT NOT NULL UNIQUE,
    reason_group TEXT NOT NULL
);

CREATE TABLE fact_orders (
    order_id TEXT PRIMARY KEY,
    date_key INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    region TEXT NOT NULL,
    payment_method TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    discount_pct REAL NOT NULL CHECK (discount_pct >= 0 AND discount_pct <= 1),
    gross_amount REAL NOT NULL CHECK (gross_amount >= 0),
    discount_amount REAL NOT NULL CHECK (discount_amount >= 0),
    net_amount REAL NOT NULL CHECK (net_amount >= 0),
    order_status TEXT NOT NULL,
    FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products (product_id)
);

CREATE TABLE fact_returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    date_key INTEGER NOT NULL,
    return_date TEXT NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    reason_id TEXT NOT NULL,
    return_qty INTEGER NOT NULL CHECK (return_qty > 0),
    refund_amount REAL NOT NULL CHECK (refund_amount >= 0),
    return_type TEXT NOT NULL CHECK (return_type IN ('Full', 'Partial')),
    return_status TEXT NOT NULL,
    condition_received TEXT NOT NULL,
    days_to_return INTEGER NOT NULL CHECK (days_to_return >= 0),
    FOREIGN KEY (order_id) REFERENCES fact_orders (order_id),
    FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products (product_id),
    FOREIGN KEY (reason_id) REFERENCES dim_reason (reason_id)
);

CREATE TABLE orphan_returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    return_date TEXT NOT NULL,
    return_qty INTEGER NOT NULL,
    refund_amount REAL NOT NULL,
    return_reason TEXT NOT NULL,
    return_status TEXT NOT NULL,
    condition_received TEXT NOT NULL,
    issue_note TEXT NOT NULL
);
