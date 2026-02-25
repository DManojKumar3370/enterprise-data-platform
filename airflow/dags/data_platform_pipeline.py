from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator


default_args = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="data_platform_pipeline",
    description="End-to-end data platform pipeline for products, sales, reviews and stock prices",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    # 1. Extract / load into staging & landing
    extract_products_sales = EmptyOperator(task_id="extract_products_sales_from_source_db")
    upload_reviews_to_minio = EmptyOperator(task_id="upload_customer_reviews_to_minio")

    # 2. Quality checks
    validate_sales_data = EmptyOperator(task_id="validate_sales_data_with_great_expectations")

    # 3. Load into warehouse (staging -> dimension/fact)
    load_dim_products = EmptyOperator(task_id="load_dim_products_to_warehouse")
    load_fact_sales = EmptyOperator(task_id="load_fact_sales_to_warehouse")

    # 4. Enriched mart table for BI
    build_fact_daily_sales = EmptyOperator(task_id="build_fact_daily_sales_dbt")

    # 5. External stock prices enrichment
    fetch_stock_prices = EmptyOperator(task_id="fetch_stock_prices_from_external_api")
    join_sales_with_stock = EmptyOperator(task_id="join_sales_with_stock_prices")

    # 6. Expose via API
    refresh_api_views = EmptyOperator(task_id="refresh_api_views_for_reporting")

    # 7. Lineage / catalog update
    update_data_catalog = EmptyOperator(task_id="update_data_catalog_lineage")

    # 8. Backup
    backup_warehouse = EmptyOperator(task_id="backup_warehouse_database")

    (
        [extract_products_sales, upload_reviews_to_minio]
        >> validate_sales_data
        >> [load_dim_products, load_fact_sales]
        >> build_fact_daily_sales
        >> fetch_stock_prices
        >> join_sales_with_stock
        >> refresh_api_views
        >> update_data_catalog
        >> backup_warehouse
    )
