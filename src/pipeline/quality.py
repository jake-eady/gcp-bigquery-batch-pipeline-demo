"""Input data quality checks used by the demo pipeline.

This module contains small, deterministic checks that validate the
expected schema and basic invariants of the extracted input frames.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Iterable

import pandas as pd

from .extract import ExtractedData


logger = logging.getLogger(__name__)


@dataclass
class QualityResult:
    """Result of running input data quality checks.

    Attributes:
        passed: True when no issues were found.
        issues: List of human-readable issue messages.
    """

    passed: bool
    issues: list[str]


def _require_columns(df: pd.DataFrame, columns: Iterable[str], df_name: str) -> list[str]:
    issues: list[str] = []
    for column in columns:
        if column not in df.columns:
            issues.append(f"{df_name}: missing required column '{column}'")
    return issues


def _assert_not_null(df: pd.DataFrame, columns: Iterable[str], df_name: str) -> list[str]:
    issues: list[str] = []
    for column in columns:
        if df[column].isna().any():
            issues.append(f"{df_name}: null values found in '{column}'")
    return issues


def _assert_unique(df: pd.DataFrame, column: str, df_name: str) -> list[str]:
    if not df[column].is_unique:
        return [f"{df_name}: duplicate values found in '{column}'"]
    return []


def _assert_foreign_key(child: pd.Series, parent: pd.Series, label: str) -> list[str]:
    invalid = set(child.astype(int)) - set(parent.astype(int))
    if invalid:
        return [f"orders: invalid {label} values found: {sorted(invalid)[:5]}"]
    return []


def validate_inputs(data: ExtractedData) -> QualityResult:
    """Run all quality checks against the extracted data and return results.

    The function collects a list of human-readable issues and returns a
    `QualityResult`. It intentionally avoids raising for validation
    failures so callers can inspect and decide how to proceed.
    """

    try:
        issues: list[str] = []

        issues += _require_columns(
            data.customers,
            [
                "customer_id",
                "customer_name",
                "segment",
                "state",
                "signup_date",
            ],
            "customers",
        )

        issues += _require_columns(
            data.products,
            ["product_id", "product_name", "category", "unit_price"],
            "products",
        )

        issues += _require_columns(
            data.orders,
            [
                "order_id",
                "order_date",
                "customer_id",
                "product_id",
                "quantity",
                "discount_pct",
            ],
            "orders",
        )

        issues += _assert_not_null(
            data.customers,
            ["customer_id", "customer_name"],
            "customers",
        )

        issues += _assert_not_null(
            data.products,
            ["product_id", "product_name", "unit_price"],
            "products",
        )

        issues += _assert_not_null(
            data.orders,
            ["order_id", "order_date", "customer_id", "product_id"],
            "orders",
        )

        issues += _assert_unique(data.customers, "customer_id", "customers")
        issues += _assert_unique(data.products, "product_id", "products")
        issues += _assert_unique(data.orders, "order_id", "orders")

        issues += _assert_foreign_key(
            data.orders["customer_id"],
            data.customers["customer_id"],
            "customer_id",
        )

        issues += _assert_foreign_key(
            data.orders["product_id"],
            data.products["product_id"],
            "product_id",
        )

        unit_price_invalid = (data.products["unit_price"] <= 0).any()
        if unit_price_invalid:
            issues.append("products: unit_price must be greater than 0")

        quantity_invalid = (data.orders["quantity"] <= 0).any()
        if quantity_invalid:
            issues.append("orders: quantity must be greater than 0")

        discounts = data.orders["discount_pct"]
        discount_invalid = ((discounts < 0) | (discounts > 0.5)).any()
        if discount_invalid:
            issues.append("orders: discount_pct must be between 0 and 0.5")

        return QualityResult(passed=not issues, issues=issues)
    except Exception:
        logger.exception("Unexpected error while validating inputs")
        raise
