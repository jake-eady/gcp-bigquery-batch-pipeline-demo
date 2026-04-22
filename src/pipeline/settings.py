"""Paths and filesystem constants used throughout the demo pipeline.

These values are defined relative to the repository layout and used by
the local pipeline runner and utilities.
"""

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
SAMPLE_DIR = DATA_DIR / "sample"
OUTPUT_DIR = DATA_DIR / "output"
SQL_DIR = BASE_DIR / "sql" / "local"
DB_PATH = OUTPUT_DIR / "local_warehouse.db"
