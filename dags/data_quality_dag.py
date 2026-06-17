from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="data_quality_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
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

    sql_validation = BashOperator(
        task_id="sql_validation",
        bash_command="python /opt/airflow/scripts/sql_validation.py"
    )

    ingest >> validate >> load_db >> sql_validation