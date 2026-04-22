"""Optional helper to publish demo tables to BigQuery.

This function is intentionally optional for users who have
`google-cloud-bigquery` installed. It performs lazy imports and logs
progress so the local demo does not require the BigQuery client.
"""

from __future__ import annotations

import logging
import sqlite3
import importlib
from typing import Iterable

import pandas as pd

from .settings import DB_PATH


logger = logging.getLogger(__name__)

TABLES_TO_PUBLISH: Iterable[str] = [
    "fct_order_lines",
    "dim_customers",
    "mart_daily_sales",
    "mart_customer_ltv",
]


def publish_to_bigquery(project_id: str, dataset_id: str) -> None:
    """Publish the listed tables to BigQuery using the provided project and dataset.

    Raises:
        RuntimeError: If the BigQuery client is not available.
        sqlite3.Error: If reading from the SQLite database fails.
    """

    try:
        bigquery = importlib.import_module("google.cloud.bigquery")
    except ImportError as exc:  # pragma: no cover - optional dependency
        logger.error("google-cloud-bigquery is not installed; cannot publish")
        raise RuntimeError(
            "google-cloud-bigquery is not installed."
            " Install it separately to publish tables."
        ) from exc

    client = bigquery.Client(project=project_id)

    try:
        with sqlite3.connect(DB_PATH) as conn:
            for table_name in TABLES_TO_PUBLISH:
                frame = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
                destination = f"{project_id}.{dataset_id}.{table_name}"
                job = client.load_table_from_dataframe(frame, destination)
                job.result()
                logger.info("Published %s to %s", table_name, destination)
    except sqlite3.Error:
        logger.exception("Failed reading tables from SQLite database %s", DB_PATH)
        raise
