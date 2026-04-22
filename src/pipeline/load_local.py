"""Load extracted DataFrames into the local SQLite warehouse.

This module prepares frames for persistence and writes them into the
SQLite database at :data:`DB_PATH`. It intentionally keeps behaviour
simple for the demo but logs operations and surfaces errors clearly.
"""

from __future__ import annotations

import logging
import sqlite3
from typing import Dict

import pandas as pd

from .extract import ExtractedData
from .settings import DB_PATH, OUTPUT_DIR


logger = logging.getLogger(__name__)


def _prepare_frames(data: ExtractedData) -> Dict[str, pd.DataFrame]:
    """Return a dict of DataFrames prepared for writing to SQL tables.

    Date columns are rendered as ISO date strings for SQLite compatibility.
    """

    customers = data.customers.copy()
    products = data.products.copy()
    orders = data.orders.copy()

    customers["signup_date"] = customers["signup_date"].dt.strftime("%Y-%m-%d")
    orders["order_date"] = orders["order_date"].dt.strftime("%Y-%m-%d")

    return {"raw_customers": customers, "raw_products": products, "raw_orders": orders}


def load_raw_tables(data: ExtractedData) -> None:
    """Write prepared frames into the SQLite database, replacing any existing DB.

    Raises:
        sqlite3.Error: If writing to the database fails.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    frames = _prepare_frames(data)

    try:
        logger.info("Writing %d tables to SQLite database %s", len(frames), DB_PATH)
        with sqlite3.connect(DB_PATH) as conn:
            for table_name, frame in frames.items():
                frame.to_sql(table_name, conn, index=False, if_exists="replace")
        logger.info("Finished writing SQLite database %s", DB_PATH)
    except sqlite3.Error:
        logger.exception("Failed to write raw tables to SQLite database %s", DB_PATH)
        raise
