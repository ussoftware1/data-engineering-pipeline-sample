# Data Engineering Pipeline Sample

A compact ETL/ELT portfolio project using **Python, SQL, DuckDB, dbt, Airflow, pytest, and GitHub Actions**.

## What it does

1. Extracts order data from CSV and customer data from JSON.
2. Validates timestamps, quantities, prices, statuses, duplicates, and customer IDs.
3. Writes valid rows to Parquet and rejected rows to CSV.
4. Loads clean data into DuckDB with an idempotent upsert.
5. Builds analytics models with dbt.
6. Runs automated tests in GitHub Actions.

## Architecture

```mermaid
flowchart LR
  A[CSV Orders] --> C[Python ETL]
  B[JSON Customers] --> C
  C --> D[Parquet Staging]
  C --> E[Rejected Rows]
  D --> F[DuckDB Warehouse]
  F --> G[dbt Models]
  H[Airflow] --> C
  H --> G
```

## Run locally

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.pipeline
pytest -q
dbt build --project-dir dbt_sample --profiles-dir dbt_sample
python scripts/show_results.py
```

macOS/Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline
pytest -q
dbt build --project-dir dbt_sample --profiles-dir dbt_sample
python scripts/show_results.py
```

## Project structure

```text
src/                 Python ETL code
dags/                Airflow DAG
dbt_sample/          dbt staging and mart models
tests/               pytest unit tests
data/raw/             Sample source data
.github/workflows/    CI pipeline
```

## Production scaling

The same design can be adapted to S3/GCS/Azure Data Lake, Snowflake/BigQuery/Redshift/PostgreSQL, managed Airflow, and Spark for larger workloads.
