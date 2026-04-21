"""Generate sample CSV data used by the pipeline.

This module creates fake `customers`, `products`, and `orders`
datasets and writes them to `data/sample/` for local development
and testing.
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path
import sys

import logging
import pandas as pd

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)

RANDOM_SEED = 42


def build_customers(n: int = 120) -> pd.DataFrame:
    """Build a synthetic `customers` DataFrame.

    Args:
        n: Number of customers to generate (default 120).

    Returns:
        A `pandas.DataFrame` with columns: `customer_id`, `customer_name`,
        `segment`, `state`, and `signup_date`.
    """

    if n <= 0:
        raise ValueError("n must be a positive integer")

    try:
        logger.info("Building %d customers", n)
        random.seed(RANDOM_SEED)
        segments = ["Enterprise", "Mid-Market", "SMB"]
        states = ["TN", "GA", "NC", "TX", "WA", "CA", "FL", "NY"]
        rows = []
        start = date(2022, 1, 1)
        for customer_id in range(1, n + 1):
            rows.append(
                {
                    "customer_id": customer_id,
                    "customer_name": f"Customer {customer_id:03d}",
                    "segment": random.choice(segments),
                    "state": random.choice(states),
                    "signup_date": start + timedelta(days=random.randint(0, 700)),
                }
            )

        df = pd.DataFrame(rows)
        logger.info("Built %d customers", df.shape[0])
        return df
    except (ValueError, TypeError):
        logger.exception("Failed to build customers")
        raise


def build_products() -> pd.DataFrame:
    """Return a small `products` DataFrame used by sample orders.

    Returns:
        A `pandas.DataFrame` with `product_id`, `product_name`, `category`,
        and `unit_price` for a handful of example products.
    """

    try:
        logger.info("Building products")
        products_list = [
            {"product_id": 1, "product_name": "Starter", "category": "Subscription", "unit_price": 49.0},
            {"product_id": 2, "product_name": "Growth", "category": "Subscription", "unit_price": 129.0},
            {"product_id": 3, "product_name": "Enterprise", "category": "Subscription", "unit_price": 349.0},
            {"product_id": 4, "product_name": "Training", "category": "Services", "unit_price": 599.0},
            {"product_id": 5, "product_name": "Support Add-On", "category": "Services", "unit_price": 199.0},
        ]
        df = pd.DataFrame(products_list)
        logger.info("Built %d products", df.shape[0])
        return df
    except (ValueError, TypeError):
        logger.exception("Failed to build products")
        raise


def build_orders(customers: pd.DataFrame, products: pd.DataFrame, days: int = 120) -> pd.DataFrame:
    """Generate synthetic `orders` over a sliding date range.

    Args:
        customers: DataFrame of customers (must include `customer_id`).
        products: DataFrame of products (must include `product_id` and `category`).
        days: Number of past days to generate orders for (default 120).

    Returns:
        A `pandas.DataFrame` containing generated order rows with columns:
        `order_id`, `order_date`, `customer_id`, `product_id`, `quantity`,
        `discount_pct`, and `sales_channel`.
    """

    if days <= 0:
        raise ValueError("days must be a positive integer")

    if not {"customer_id"}.issubset(customers.columns):
        raise ValueError("customers DataFrame must contain 'customer_id' column")
    if not {"product_id", "category"}.issubset(products.columns):
        raise ValueError("products DataFrame must contain 'product_id' and 'category' columns")

    try:
        logger.info("Building orders for last %d days", days)
        random.seed(RANDOM_SEED + 1)
        rows = []
        order_id = 1
        start = date.today() - timedelta(days=days)
        for day_offset in range(days):
            current_day = start + timedelta(days=day_offset)
            daily_orders = random.randint(5, 14)
            for _ in range(daily_orders):
                customer = customers.sample(1, random_state=random.randint(1, 999999)).iloc[0]
                product = products.sample(1, random_state=random.randint(1, 999999)).iloc[0]
                quantity = 1 if product["category"] == "Subscription" else random.randint(1, 3)
                discount_pct = random.choice([0.0, 0.0, 0.05, 0.1])
                rows.append(
                    {
                        "order_id": order_id,
                        "order_date": current_day,
                        "customer_id": int(customer["customer_id"]),
                        "product_id": int(product["product_id"]),
                        "quantity": quantity,
                        "discount_pct": discount_pct,
                        "sales_channel": random.choice(["Direct", "Partner", "Web"]),
                    }
                )
                order_id += 1

        df = pd.DataFrame(rows)
        logger.info("Built %d orders", df.shape[0])
        return df
    except (ValueError, KeyError, TypeError):
        logger.exception("Failed to build orders")
        raise


def main() -> None:
    """Generate sample datasets and write CSV files to `data/sample/`.

    This function is intended as a simple CLI entrypoint when running the
    module directly.
    """

    output_dir = Path("data/sample")
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        logger.info("Starting sample data generation")
        customers = build_customers()
        products = build_products()
        orders = build_orders(customers, products)

        logger.info("Generated datasets: customers=%d products=%d orders=%d", customers.shape[0], products.shape[0], orders.shape[0])

        customers_path = output_dir / "customers.csv"
        products_path = output_dir / "products.csv"
        orders_path = output_dir / "orders.csv"

        customers.to_csv(customers_path, index=False)
        logger.info("Wrote customers to %s", customers_path.resolve())
        products.to_csv(products_path, index=False)
        logger.info("Wrote products to %s", products_path.resolve())
        orders.to_csv(orders_path, index=False)
        logger.info("Wrote orders to %s", orders_path.resolve())
    except (OSError, ValueError, pd.errors.EmptyDataError):
        logger.exception("Error generating sample data")
        sys.exit(1)


if __name__ == "__main__":
    main()
