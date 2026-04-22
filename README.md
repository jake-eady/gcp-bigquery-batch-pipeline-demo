# GCP / BigQuery Batch Pipeline Demo

I built this project to show the kind of batch pipeline work I enjoy most: taking raw operational data, validating it, loading it into a warehouse, and turning it into something that is easier to report on and support.

The project runs locally so it is easy to clone and test, but the structure is intentionally modeled after the kinds of ETL / ELT patterns I would use in a GCP + BigQuery environment.

## What this project does

This pipeline:

- ingests raw CSV data
- runs basic data quality checks before loading
- stages data into a local warehouse
- builds analytics-ready models with layered SQL
- exports business-facing outputs for reporting

I wanted this repo to feel practical rather than flashy. It is meant to reflect real data engineering work: clean structure, repeatable execution, and a path from messy inputs to usable outputs.

## Why I built it

A lot of my background has been in batch processing, SQL-heavy transformation work, pipeline modernization, and production-minded data engineering. This project is a small public example of that kind of work.

It highlights:

- Python orchestration
- SQL-based transformation layers
- batch processing
- data quality validation
- warehouse modeling
- local development with a cloud-friendly promotion path

## Project structure

```text
gcp-bigquery-batch-pipeline-demo/
├── README.md
├── COMMIT_PLAN.md
├── requirements.txt
├── data/
│   ├── sample/
│   └── output/
├── scripts/
│   └── generate_sample_data.py
├── sql/
│   ├── local/
│   │   ├── 01_stg_customers.sql
│   │   ├── 02_stg_products.sql
│   │   ├── 03_stg_orders.sql
│   │   ├── 04_fct_order_lines.sql
│   │   ├── 05_dim_customers.sql
│   │   ├── 06_mart_daily_sales.sql
│   │   └── 07_mart_customer_ltv.sql
│   └── bigquery/
│       └── README.md
├── src/
│   └── pipeline/
│       ├── extract.py
│       ├── load_local.py
│       ├── publish_bigquery.py
│       ├── quality.py
│       ├── report.py
│       ├── run_pipeline.py
│       ├── settings.py
│       └── transform.py
└── tests/
    └── test_quality.py
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/generate_sample_data.py
python -m src.pipeline.run_pipeline
```

## Outputs

After the pipeline runs, it creates:

- `data/output/local_warehouse.db`
- `data/output/daily_sales.csv`
- `data/output/customer_ltv.csv`
- `data/output/pipeline_summary.json`

## Design notes

I used SQLite for local execution so the project stays lightweight and easy to run, but I separated the logic in a way that could translate cleanly to a BigQuery-backed workflow later.

A few choices I made on purpose:

- **layered SQL models** so staging, fact, dimension, and mart logic are easy to follow
- **basic quality checks up front** so bad records do not silently flow through the pipeline
- **modular Python scripts** so extract, load, validation, transformation, and reporting are not mixed together
- **a BigQuery promotion stub** to show how the same structure could move into a cloud warehouse

## What I would improve next

If I kept extending this project, the next steps would be:

- add orchestration and scheduling
- add richer test coverage and schema checks
- parameterize environments more cleanly
- push the reporting layer into a dashboard or BI-friendly semantic layer

## How I would describe this project

> I built a local-first batch data pipeline in Python and SQL that ingests raw data, validates it, stages it into a warehouse, and produces analytics-ready outputs. I structured it to mirror the kinds of patterns I would use for GCP / BigQuery work while keeping the project easy to run and inspect locally.
