"""Execute local SQL model scripts against the demo SQLite warehouse.

This module reads SQL files from :data:`SQL_DIR` and runs them against
the SQLite database at :data:`DB_PATH`.
"""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path
from typing import List

from .settings import DB_PATH, SQL_DIR


logger = logging.getLogger(__name__)


def _iter_sql_files() -> List[Path]:
    """Return a sorted list of SQL files to execute.

    Files are read in alphanumeric order which typically maps to the
    intended model order in the `sql/local` folder.
    """

    return sorted(SQL_DIR.glob("*.sql"))


def run_sql_models() -> None:
    """Execute all SQL model scripts against the SQLite database.

    Raises:
        sqlite3.Error: If executing any SQL statement fails.
    """

    try:
        logger.info("Running SQL models from %s against %s", SQL_DIR, DB_PATH)
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            for sql_file in _iter_sql_files():
                sql_text = sql_file.read_text(encoding="utf-8")
                cursor.executescript(sql_text)
            conn.commit()
        logger.info("Completed running SQL models")
    except sqlite3.Error:
        logger.exception("Failed while running SQL models")
        raise
