CREATE TABLE dim_date (
    date_key NUMBER(8) PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year NUMBER(4) NOT NULL,
    quarter NUMBER(1) NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month NUMBER(2) NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name VARCHAR2(10) NOT NULL,
    day_of_week VARCHAR2(15) NOT NULL,
    is_weekend NUMBER(1) NOT NULL CHECK (is_weekend IN (0, 1))
);

CREATE TABLE dim_customers (
    customer_id VARCHAR2(20) PRIMARY KEY,
    customer_name VARCHAR2(100) NOT NULL,
    segment VARCHAR2(30) NOT NULL,
    region VARCHAR2(30) NOT NULL,
    city VARCHAR2(50) NOT NULL,
    signup_date DATE NOT NULL
);

CREATE TABLE dim_products (
    product_id VARCHAR2(20) PRIMARY KEY,
    product_name VARCHAR2(120) NOT NULL,
    category VARCHAR2(50) NOT NULL,
    sub_category VARCHAR2(50) NOT NULL,
    unit_price NUMBER(10, 2) NOT NULL CHECK (unit_price > 0),
    unit_cost NUMBER(10, 2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE dim_reason (
    reason_id VARCHAR2(20) PRIMARY KEY,
    return_reason VARCHAR2(80) NOT NULL UNIQUE,
    reason_group VARCHAR2(50) NOT NULL
);

CREATE TABLE fact_orders (
    order_id VARCHAR2(20) PRIMARY KEY,
    date_key NUMBER(8) NOT NULL,
    order_date DATE NOT NULL,
    customer_id VARCHAR2(20) NOT NULL,
    product_id VARCHAR2(20) NOT NULL,
    region VARCHAR2(30) NOT NULL,
    payment_method VARCHAR2(30) NOT NULL,
    quantity NUMBER(6) NOT NULL CHECK (quantity > 0),
    unit_price NUMBER(10, 2) NOT NULL CHECK (unit_price > 0),
    discount_pct NUMBER(5, 4) NOT NULL CHECK (discount_pct >= 0 AND discount_pct <= 1),
    gross_amount NUMBER(12, 2) NOT NULL CHECK (gross_amount >= 0),
    discount_amount NUMBER(12, 2) NOT NULL CHECK (discount_amount >= 0),
    net_amount NUMBER(12, 2) NOT NULL CHECK (net_amount >= 0),
    order_status VARCHAR2(30) NOT NULL,
    CONSTRAINT fk_orders_date FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    CONSTRAINT fk_orders_cust FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    CONSTRAINT fk_orders_prod FOREIGN KEY (product_id) REFERENCES dim_products (product_id)
);

CREATE TABLE fact_returns (
    return_id VARCHAR2(20) PRIMARY KEY,
    order_id VARCHAR2(20) NOT NULL,
    date_key NUMBER(8) NOT NULL,
    return_date DATE NOT NULL,
    customer_id VARCHAR2(20) NOT NULL,
    product_id VARCHAR2(20) NOT NULL,
    reason_id VARCHAR2(20) NOT NULL,
    return_qty NUMBER(6) NOT NULL CHECK (return_qty > 0),
    refund_amount NUMBER(12, 2) NOT NULL CHECK (refund_amount >= 0),
    return_type VARCHAR2(15) NOT NULL CHECK (return_type IN ('Full', 'Partial')),
    return_status VARCHAR2(30) NOT NULL,
    condition_received VARCHAR2(40) NOT NULL,
    days_to_return NUMBER(5) NOT NULL CHECK (days_to_return >= 0),
    CONSTRAINT fk_returns_order FOREIGN KEY (order_id) REFERENCES fact_orders (order_id),
    CONSTRAINT fk_returns_date FOREIGN KEY (date_key) REFERENCES dim_date (date_key),
    CONSTRAINT fk_returns_cust FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id),
    CONSTRAINT fk_returns_prod FOREIGN KEY (product_id) REFERENCES dim_products (product_id),
    CONSTRAINT fk_returns_reason FOREIGN KEY (reason_id) REFERENCES dim_reason (reason_id)
);

CREATE TABLE orphan_returns (
    return_id VARCHAR2(20) PRIMARY KEY,
    order_id VARCHAR2(20) NOT NULL,
    return_date DATE NOT NULL,
    return_qty NUMBER(6) NOT NULL,
    refund_amount NUMBER(12, 2) NOT NULL,
    return_reason VARCHAR2(80) NOT NULL,
    return_status VARCHAR2(30) NOT NULL,
    condition_received VARCHAR2(40) NOT NULL,
    issue_note VARCHAR2(150) NOT NULL
);

CREATE OR REPLACE VIEW vw_category_return_summary AS
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    SUM(o.quantity) AS units_sold,
    SUM(NVL(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(CASE WHEN NVL(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(NVL(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.category;

CREATE OR REPLACE VIEW vw_product_return_summary AS
WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    p.product_id,
    p.product_name,
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(o.quantity) AS units_sold,
    SUM(NVL(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(NVL(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(NVL(r.total_refund, 0)), 2) AS total_refund_amount
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.product_id, p.product_name, p.category;
