from src.config import get_settings
from src.extract import extract_customers, extract_orders
from src.transform import transform_orders
from src.load import load_to_duckdb


def run_pipeline() -> dict[str, int]:
    s = get_settings()
    orders = extract_orders(s.orders, s.extracted_orders)
    customers = extract_customers(s.customers, s.extracted_customers)
    valid, rejected = transform_orders(
        s.extracted_orders, s.extracted_customers, s.valid_orders, s.rejected_orders
    )
    warehouse = load_to_duckdb(s.valid_orders, s.warehouse)
    return {
        "orders_extracted": orders,
        "customers_extracted": customers,
        "valid_rows": valid,
        "rejected_rows": rejected,
        "warehouse_rows": warehouse,
    }


if __name__ == "__main__":
    print(run_pipeline())
