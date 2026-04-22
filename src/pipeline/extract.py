"""CSV input extraction helpers for the demo pipeline.

This module provides a small helper for loading the local sample CSV
inputs used by the pipeline. It returns an `ExtractedData` container with
three `pandas.DataFrame` objects for customers, products and orders.

The CSV files are expected to live under :data:`SAMPLE_DIR` defined in
`.settings` and contain date columns that are parsed into
``datetime64[ns]`` where applicable.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .settings import SAMPLE_DIR


@dataclass
class ExtractedData:
    """Container for the three input DataFrames returned by loaders.

    Attributes:
        customers: DataFrame of customer records (signup_date parsed).
        products: DataFrame of product catalogue rows.
        orders: DataFrame of order rows (order_date parsed).
    """

    customers: pd.DataFrame
    products: pd.DataFrame
    orders: pd.DataFrame


def load_csv_inputs() -> ExtractedData:
    """Load sample CSV inputs from `SAMPLE_DIR` and return an `ExtractedData`.

    The function reads the three CSV files used by the local pipeline:
    `customers.csv`, `products.csv`, and `orders.csv`. It parses
    ``signup_date`` and ``order_date`` into pandas datetimes.

    Returns:
        ExtractedData: dataclass bundling the three loaded DataFrames.
    """

    return ExtractedData(
        customers=pd.read_csv(SAMPLE_DIR / "customers.csv", parse_dates=["signup_date"]),
        products=pd.read_csv(SAMPLE_DIR / "products.csv"),
        orders=pd.read_csv(SAMPLE_DIR / "orders.csv", parse_dates=["order_date"]),
    )
