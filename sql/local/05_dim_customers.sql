DROP TABLE IF EXISTS dim_customers;
CREATE TABLE dim_customers AS
SELECT
    c.customer_id,
    c.customer_name,
    c.segment,
    c.state,
    c.signup_date,
    COALESCE(COUNT(f.order_id), 0) AS lifetime_orders,
    COALESCE(ROUND(SUM(f.line_revenue), 2), 0) AS lifetime_revenue
FROM stg_customers c
LEFT JOIN fct_order_lines f
    ON c.customer_id = f.customer_id
GROUP BY 1, 2, 3, 4, 5;
