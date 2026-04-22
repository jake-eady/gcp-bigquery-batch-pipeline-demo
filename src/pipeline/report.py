"""Export reporting artifacts from the local warehouse.

This module reads reporting tables from the local SQLite database and
exports CSVs and a small JSON summary into the output directory.
"""

from __future__ import annotations

import json
import logging
import sqlite3
from typing import Dict, Any

import pandas as pd

from .settings import DB_PATH, OUTPUT_DIR


logger = logging.getLogger(__name__)


def export_reports() -> Dict[str, Any]:
    """Export CSV reports and return a summary dictionary.

    Raises:
        sqlite3.Error: If reading from the database fails.
        OSError: If writing files fails.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    try:
        with sqlite3.connect(DB_PATH) as conn:
            daily_sales_sql = "SELECT * FROM mart_daily_sales ORDER BY order_date"
            daily_sales = pd.read_sql_query(daily_sales_sql, conn)

            customer_ltv_sql = (
                "SELECT * FROM mart_customer_ltv "
                "ORDER BY total_revenue DESC, customer_id"
            )
            customer_ltv = pd.read_sql_query(customer_ltv_sql, conn)

        daily_sales.to_csv(OUTPUT_DIR / "daily_sales.csv", index=False)
        customer_ltv.to_csv(OUTPUT_DIR / "customer_ltv.csv", index=False)

        total_revenue = round(float(daily_sales["gross_revenue"].sum()), 2)
        max_single_day = round(float(daily_sales["gross_revenue"].max()), 2)

        summary = {
            "daily_sales_rows": len(daily_sales),
            "customer_ltv_rows": len(customer_ltv),
            "total_revenue": total_revenue,
            "max_single_day_revenue": max_single_day,
        }

        (OUTPUT_DIR / "pipeline_summary.json").write_text(
            json.dumps(summary, indent=2), encoding="utf-8"
        )
        logger.info("Exported reports to %s", OUTPUT_DIR)
        return summary
    except (sqlite3.Error, OSError, pd.errors.EmptyDataError):
        logger.exception("Failed to export reports from %s", DB_PATH)
        raise
