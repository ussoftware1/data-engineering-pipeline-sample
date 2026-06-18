from pathlib import Path
import pandas as pd


def extract_orders(source: Path, destination: Path) -> int:
    frame = pd.read_csv(source, dtype=str)
    destination.parent.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(destination, index=False)
    return len(frame)


def extract_customers(source: Path, destination: Path) -> int:
    frame = pd.read_json(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(destination, index=False)
    return len(frame)
