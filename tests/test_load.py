from pathlib import Path
import pandas as pd
from src.load import load_to_duckdb


def test_load_is_idempotent(tmp_path: Path):
    parquet = tmp_path / "orders.parquet"
    db = tmp_path / "warehouse.duckdb"
    pd.DataFrame([{"order_id":"1","value":10}]).to_parquet(parquet, index=False)
    assert load_to_duckdb(parquet, db) == 1
    assert load_to_duckdb(parquet, db) == 1
