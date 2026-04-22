DROP TABLE IF EXISTS fct_order_lines;
CREATE TABLE fct_order_lines AS
SELECT
    o.order_id,
    o.order_date,
    o.customer_id,
    o.product_id,
    p.category,
    o.sales_channel,
    o.quantity,
    p.unit_price,
    o.discount_pct,
    ROUND(o.quantity * p.unit_price * (1 - o.discount_pct), 2) AS line_revenue
FROM stg_orders o
JOIN stg_products p
    ON o.product_id = p.product_id;
