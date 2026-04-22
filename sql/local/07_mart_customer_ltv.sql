DROP TABLE IF EXISTS mart_customer_ltv;
CREATE TABLE mart_customer_ltv AS
SELECT
    customer_id,
    customer_name,
    segment,
    state,
    lifetime_orders,
    lifetime_revenue AS total_revenue,
    CASE
        WHEN lifetime_orders = 0 THEN 0
        ELSE ROUND(lifetime_revenue / lifetime_orders, 2)
    END AS avg_order_value
FROM dim_customers;
