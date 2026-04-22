"""Top-level pipeline runner for the local demo.

This module orchestrates the extract -> quality -> load -> transform -> report
steps for the local SQLite-based demo pipeline. It configures logging and
exits with a non-zero status on failure.
"""

from __future__ import annotations

import logging
import sys
import sqlite3

from .extract import load_csv_inputs
from .load_local import load_raw_tables
from .quality import validate_inputs
from .report import export_reports
from .transform import run_sql_models


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    """Run the pipeline end-to-end for local development.

    Exits the process with a non-zero status when errors occur or when
    quality checks fail.
    """

    try:
        data = load_csv_inputs()
        quality_result = validate_inputs(data)

        if not quality_result.passed:
            logger.error("Quality checks failed:")
            for issue in quality_result.issues:
                logger.error("- %s", issue)
            raise SystemExit(1)

        load_raw_tables(data)
        run_sql_models()
        summary = export_reports()

        logger.info("Pipeline completed successfully.")
        for key, value in summary.items():
            logger.info("%s: %s", key, value)
    except (sqlite3.Error, OSError, RuntimeError, ValueError) as exc:
        logger.exception("Pipeline failed: %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
