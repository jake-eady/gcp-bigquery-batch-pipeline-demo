from __future__ import annotations

import pandas as pd

from src.pipeline.extract import ExtractedData
from src.pipeline.quality import validate_inputs


def _base_data() -> ExtractedData:
    return ExtractedData(
        customers=pd.DataFrame(
            [
                {"customer_id": 1, "customer_name": "A", "segment": "SMB", "state": "TN", "signup_date": "2024-01-01"}
            ]
        ),
        products=pd.DataFrame(
            [{"product_id": 1, "product_name": "Starter", "category": "Subscription", "unit_price": 49.0}]
        ),
        orders=pd.DataFrame(
            [
                {
                    "order_id": 100,
                    "order_date": "2024-01-15",
                    "customer_id": 1,
                    "product_id": 1,
                    "quantity": 1,
                    "discount_pct": 0.0,
                    "sales_channel": "Direct",
                }
            ]
        ),
    )


def test_quality_passes_for_valid_data() -> None:
    result = validate_inputs(_base_data())
    assert result.passed
    assert result.issues == []


def test_quality_fails_for_invalid_foreign_key() -> None:
    data = _base_data()
    data.orders.loc[0, "customer_id"] = 999
    result = validate_inputs(data)
    assert not result.passed
    assert any("invalid customer_id" in issue for issue in result.issues)
