from pathlib import Path
import duckdb


def load_to_duckdb(parquet_path: Path, warehouse_path: Path) -> int:
    warehouse_path.parent.mkdir(parents=True, exist_ok=True)
    with duckdb.connect(str(warehouse_path)) as con:
        con.execute("CREATE SCHEMA IF NOT EXISTS raw")
        con.execute(
            "CREATE TABLE IF NOT EXISTS raw.orders_enriched AS SELECT * FROM read_parquet(?) WHERE 1=0",
            [str(parquet_path)],
        )
        con.execute(
            "DELETE FROM raw.orders_enriched WHERE order_id IN (SELECT order_id FROM read_parquet(?))",
            [str(parquet_path)],
        )
        con.execute(
            "INSERT INTO raw.orders_enriched SELECT * FROM read_parquet(?)",
            [str(parquet_path)],
        )
        return int(con.execute("SELECT COUNT(*) FROM raw.orders_enriched").fetchone()[0])
