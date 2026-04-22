# BigQuery promotion approach

The local demo uses SQLite for convenience, but the table layers map cleanly to a BigQuery promotion path.

Recommended production shape:

1. Land raw files in **Cloud Storage**
2. Load raw tables into a **raw** dataset in BigQuery
3. Run stage + mart SQL in a scheduled job, Cloud Composer DAG, or CI/CD deployment
4. Publish the analytics-ready tables to a curated dataset

Example dataset pattern:

- `raw.customers`
- `raw.products`
- `raw.orders`
- `analytics.stg_customers`
- `analytics.stg_products`
- `analytics.stg_orders`
- `analytics.fct_order_lines`
- `analytics.dim_customers`
- `analytics.mart_daily_sales`
- `analytics.mart_customer_ltv`

The optional `publish_bigquery.py` module can load locally built marts into BigQuery when credentials are available.
