from pathlib import Path
import duckdb

db = Path(__file__).resolve().parents[1] / "db/warehouse.duckdb"
with duckdb.connect(str(db), read_only=True) as con:
    print(con.execute("select * from marts.fct_daily_sales order by order_date, country").fetchdf())
    print(con.execute("select * from marts.dim_customer_value order by lifetime_net_value desc").fetchdf())
