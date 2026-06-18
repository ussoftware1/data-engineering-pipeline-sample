from dataclasses import dataclass
from pathlib import Path
import os


@dataclass(frozen=True)
class Settings:
    root: Path
    orders: Path
    customers: Path
    extracted_orders: Path
    extracted_customers: Path
    valid_orders: Path
    rejected_orders: Path
    warehouse: Path


def get_settings() -> Settings:
    root = Path(os.getenv("PROJECT_ROOT", Path(__file__).resolve().parents[1])).resolve()
    return Settings(
        root=root,
        orders=root / "data/raw/orders.csv",
        customers=root / "data/raw/customers.json",
        extracted_orders=root / "data/staging/orders_extracted.parquet",
        extracted_customers=root / "data/staging/customers_extracted.parquet",
        valid_orders=root / "data/staging/orders_enriched.parquet",
        rejected_orders=root / "data/staging/rejected_orders.csv",
        warehouse=root / "db/warehouse.duckdb",
    )
