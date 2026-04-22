DROP TABLE IF EXISTS stg_customers;
CREATE TABLE stg_customers AS
SELECT
    CAST(customer_id AS INTEGER) AS customer_id,
    TRIM(customer_name) AS customer_name,
    TRIM(segment) AS segment,
    UPPER(TRIM(state)) AS state,
    signup_date
FROM raw_customers;
