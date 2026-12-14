WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
),
monthly_stats AS (
    SELECT
        d.year,
        d.month,
        d.month_name,
        COUNT(o.order_id) AS total_orders,
        SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
        SUM(o.quantity) AS units_sold,
        SUM(COALESCE(r.returned_units, 0)) AS returned_units,
        ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
        ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount
    FROM fact_orders o
    JOIN dim_date d ON o.date_key = d.date_key
    LEFT JOIN order_returns r ON o.order_id = r.order_id
    GROUP BY d.year, d.month, d.month_name
)
SELECT
    year,
    month,
    month_name,
    total_orders,
    returned_orders,
    ROUND(returned_orders * 100.0 / total_orders, 2) AS order_return_rate_pct,
    units_sold,
    returned_units,
    ROUND(returned_units * 100.0 / units_sold, 2) AS unit_return_rate_pct,
    net_sales_amount,
    total_refund_amount,
    ROUND(total_refund_amount * 100.0 / net_sales_amount, 2) AS refund_rate_pct,
    LAG(total_refund_amount) OVER (ORDER BY year, month) AS prev_month_refund,
    ROUND(total_refund_amount - COALESCE(LAG(total_refund_amount) OVER (ORDER BY year, month), total_refund_amount), 2) AS mom_refund_change
FROM monthly_stats
ORDER BY year, month;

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
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    SUM(o.quantity) AS units_sold,
    SUM(COALESCE(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.category
ORDER BY unit_return_rate_pct DESC;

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
    SUM(COALESCE(r.returned_units, 0)) AS returned_units,
    ROUND(SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity), 2) AS unit_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    CASE
        WHEN SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity) >= 25.0 THEN 'High Risk'
        WHEN SUM(COALESCE(r.returned_units, 0)) * 100.0 / SUM(o.quantity) >= 15.0 THEN 'Moderate Risk'
        ELSE 'Low Risk'
    END AS return_risk_tier
FROM fact_orders o
JOIN dim_products p ON o.product_id = p.product_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY unit_return_rate_pct DESC, total_refund_amount DESC;

WITH order_returns AS (
    SELECT
        order_id,
        COUNT(*) AS return_events,
        SUM(return_qty) AS returned_units,
        SUM(refund_amount) AS total_refund,
        AVG(days_to_return) AS avg_days
    FROM fact_returns
    GROUP BY order_id
)
SELECT
    o.region,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct,
    ROUND(AVG(r.avg_days), 2) AS avg_days_to_return
FROM fact_orders o
JOIN dim_customers c ON o.customer_id = c.customer_id
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY o.region
ORDER BY total_refund_amount DESC;

SELECT
    dr.return_reason,
    dr.reason_group,
    COUNT(fr.return_id) AS return_count,
    SUM(fr.return_qty) AS returned_units,
    ROUND(SUM(fr.refund_amount), 2) AS total_refund_amount,
    ROUND(SUM(fr.refund_amount) * 100.0 / (SELECT SUM(refund_amount) FROM fact_returns), 2) AS refund_share_pct
FROM fact_returns fr
JOIN dim_reason dr ON fr.reason_id = dr.reason_id
GROUP BY dr.return_reason, dr.reason_group
ORDER BY return_count DESC, total_refund_amount DESC
LIMIT 5;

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
    CASE
        WHEN o.discount_pct = 0 THEN 'No Discount (0%)'
        WHEN o.discount_pct <= 0.10 THEN 'Low Discount (1%-10%)'
        ELSE 'High Discount (15%+)'
    END AS discount_band,
    COUNT(o.order_id) AS total_orders,
    SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(SUM(CASE WHEN COALESCE(r.return_events, 0) > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(o.order_id), 2) AS order_return_rate_pct,
    ROUND(SUM(o.net_amount), 2) AS net_sales_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)), 2) AS total_refund_amount,
    ROUND(SUM(COALESCE(r.total_refund, 0)) * 100.0 / SUM(o.net_amount), 2) AS refund_rate_pct
FROM fact_orders o
LEFT JOIN order_returns r ON o.order_id = r.order_id
GROUP BY discount_band
ORDER BY order_return_rate_pct DESC;

SELECT
    return_type AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM fact_returns
GROUP BY return_type
UNION ALL
SELECT
    'Repeated-Return Orders' AS audit_category,
    COUNT(*) AS record_count,
    SUM(total_units) AS total_units,
    ROUND(SUM(total_refund), 2) AS total_refund_amount
FROM (
    SELECT order_id, SUM(return_qty) AS total_units, SUM(refund_amount) AS total_refund
    FROM fact_returns
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
UNION ALL
SELECT
    'Orphan Returns (No Matching Order)' AS audit_category,
    COUNT(*) AS record_count,
    SUM(return_qty) AS total_units,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM orphan_returns;
