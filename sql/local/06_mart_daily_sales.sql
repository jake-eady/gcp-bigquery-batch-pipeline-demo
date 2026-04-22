DROP TABLE IF EXISTS mart_daily_sales;
CREATE TABLE mart_daily_sales AS
SELECT
    order_date,
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS active_customers,
    ROUND(SUM(line_revenue), 2) AS gross_revenue,
    ROUND(AVG(line_revenue), 2) AS avg_line_revenue
FROM fct_order_lines
GROUP BY 1;
