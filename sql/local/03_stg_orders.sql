DROP TABLE IF EXISTS stg_orders;
CREATE TABLE stg_orders AS
SELECT
    CAST(order_id AS INTEGER) AS order_id,
    order_date,
    CAST(customer_id AS INTEGER) AS customer_id,
    CAST(product_id AS INTEGER) AS product_id,
    CAST(quantity AS INTEGER) AS quantity,
    CAST(discount_pct AS REAL) AS discount_pct,
    sales_channel
FROM raw_orders;
