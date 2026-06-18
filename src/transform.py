from pathlib import Path
import pandas as pd

ALLOWED_STATUSES = {"COMPLETED", "REFUNDED", "CANCELLED"}


def transform_orders(
    orders_path: Path,
    customers_path: Path,
    valid_output: Path,
    rejected_output: Path,
) -> tuple[int, int]:
    orders = pd.read_parquet(orders_path)
    customers = pd.read_parquet(customers_path)

    orders.columns = [c.strip().lower() for c in orders.columns]
    customers.columns = [c.strip().lower() for c in customers.columns]

    orders["order_id"] = orders["order_id"].astype("string").str.strip()
    orders["customer_id"] = orders["customer_id"].astype("string").str.strip()
    orders["status"] = orders["status"].astype("string").str.strip().str.upper()
    orders["order_ts"] = pd.to_datetime(orders["order_ts"], errors="coerce", utc=True)
    orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
    orders["unit_price"] = pd.to_numeric(orders["unit_price"], errors="coerce")

    duplicate_mask = orders.duplicated("order_id", keep="first")
    duplicates = orders.loc[duplicate_mask].copy()
    working = orders.loc[~duplicate_mask].copy()

    enriched = working.merge(
        customers[["customer_id", "customer_name", "country"]],
        on="customer_id",
        how="left",
        validate="many_to_one",
    )

    reasons = pd.Series("", index=enriched.index, dtype="string")

    def add_reason(mask: pd.Series, label: str) -> None:
        nonlocal reasons
        reasons.loc[mask] = reasons.loc[mask].apply(lambda x: f"{x};{label}" if x else label)

    add_reason(enriched["order_ts"].isna(), "invalid_order_ts")
    add_reason(enriched["quantity"].isna() | enriched["quantity"].le(0), "invalid_quantity")
    add_reason(enriched["unit_price"].isna() | enriched["unit_price"].lt(0), "invalid_unit_price")
    add_reason(~enriched["status"].isin(ALLOWED_STATUSES), "invalid_status")
    add_reason(enriched["customer_name"].isna(), "unknown_customer")

    enriched["gross_amount"] = (enriched["quantity"] * enriched["unit_price"]).round(2)
    enriched["net_amount"] = enriched["gross_amount"]
    enriched.loc[enriched["status"].eq("REFUNDED"), "net_amount"] *= -1
    enriched.loc[enriched["status"].eq("CANCELLED"), "net_amount"] = 0
    enriched["order_date"] = enriched["order_ts"].dt.date

    valid = enriched.loc[reasons.eq("")].copy()
    rejected = enriched.loc[~reasons.eq("")].copy()
    rejected["rejection_reason"] = reasons.loc[rejected.index]

    if not duplicates.empty:
        duplicates["rejection_reason"] = "duplicate_order_id"
        rejected = pd.concat([rejected, duplicates], ignore_index=True, sort=False)

    valid_output.parent.mkdir(parents=True, exist_ok=True)
    valid.to_parquet(valid_output, index=False)
    rejected.to_csv(rejected_output, index=False)
    return len(valid), len(rejected)
