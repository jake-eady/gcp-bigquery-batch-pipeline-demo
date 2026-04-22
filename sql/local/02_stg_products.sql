DROP TABLE IF EXISTS stg_products;
CREATE TABLE stg_products AS
SELECT
    CAST(product_id AS INTEGER) AS product_id,
    TRIM(product_name) AS product_name,
    TRIM(category) AS category,
    CAST(unit_price AS REAL) AS unit_price
FROM raw_products;
