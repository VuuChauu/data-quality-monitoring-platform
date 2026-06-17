from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="data_quality_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["data-quality", "de-project"]
) as dag:

    ingest = BashOperator(
        task_id="ingest_data",
        bash_command="python /opt/airflow/scripts/ingest_data.py"
    )

    validate = BashOperator(
        task_id="validate_data",
        bash_command="python /opt/airflow/scripts/validate_data.py"
    )

    load_db = BashOperator(
        task_id="load_to_db",
        bash_command="python /opt/airflow/scripts/load_to_db.py"
    )

    sql_validate = BashOperator(
        task_id="sql_validation",
        bash_command="python /opt/airflow/scripts/sql_validation.py"
    )
    upload_raw = BashOperator(
        task_id="upload_raw_to_s3",
        bash_command="python /opt/airflow/scripts/upload_to_s3.py"
    )

    upload_report = BashOperator(
        task_id="upload_report_to_s3",
        bash_command="python /opt/airflow/scripts/upload_report_to_s3.py"
    )
    ingest >> upload_raw >> validate
    validate >> upload_report
    validate >> load_db >> sql_validate