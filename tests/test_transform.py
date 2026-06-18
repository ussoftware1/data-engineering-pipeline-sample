from pathlib import Path
import pandas as pd
from src.transform import transform_orders


def test_transform(tmp_path: Path):
    orders = pd.DataFrame([
        {"order_id":"1","customer_id":"C1","order_ts":"2026-06-01T10:00:00Z","product":"Keyboard","quantity":"2","unit_price":"50","status":"completed"},
        {"order_id":"2","customer_id":"C1","order_ts":"bad-date","product":"Mouse","quantity":"1","unit_price":"20","status":"completed"},
    ])
    customers = pd.DataFrame([{"customer_id":"C1","customer_name":"Acme","country":"LB"}])
    op, cp = tmp_path/"o.parquet", tmp_path/"c.parquet"
    vp, rp = tmp_path/"v.parquet", tmp_path/"r.csv"
    orders.to_parquet(op, index=False)
    customers.to_parquet(cp, index=False)
    valid, rejected = transform_orders(op, cp, vp, rp)
    assert valid == 1
    assert rejected == 1
    assert pd.read_parquet(vp).iloc[0]["gross_amount"] == 100
