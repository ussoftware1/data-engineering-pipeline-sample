from datetime import datetime, timedelta
from pathlib import Path
import os, sys
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

ROOT = Path(os.getenv("PROJECT_ROOT", "/opt/airflow/data-engineering-pipeline-sample"))
sys.path.insert(0, str(ROOT))
from src.pipeline import run_pipeline

with DAG(
    dag_id="ecommerce_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["etl", "dbt", "duckdb"],
) as dag:
    etl = PythonOperator(task_id="python_etl", python_callable=run_pipeline)
    dbt = BashOperator(
        task_id="dbt_build",
        bash_command=f"cd {ROOT} && dbt build --project-dir dbt_sample --profiles-dir dbt_sample",
    )
    etl >> dbt
