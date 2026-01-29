import sys
import os
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
from pathlib import Path

# 1. This tells Airflow to look in your project root for the 'src' folder
root = Path(__file__).resolve().parent.parent
sys.path.append(str(root))

# Define the default settings
default_args = {
    'owner': 'data_engineer',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# 2. Define the logic that the task will execute
def run_etl():
    # We import inside the function to avoid errors during Airflow's initial scan
    from src.extract import extract_data
    from src.transform import transform_data  # Changed 'transform' to 'transform_data'
    from src.load import save_as_parquet

    # Execute the steps in order
    # Step 1: Extract (returns file path)
    raw_csv_path = extract_data()
    
    # Step 2: Transform (receives raw path, returns transformed path)
    transformed_csv_path = transform_data(raw_csv_path)
    
    # Step 3: Load (receives transformed path, saves to Parquet)
    save_as_parquet(transformed_csv_path)

# 3. Create the DAG Object
with DAG(
    dag_id='github_logs_to_parquet',
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule_interval='@hourly', 
    catchup=False 
) as dag:

    # 4. Define the Task (Must be outside the run_etl function!)
    etl_task = PythonOperator(
        task_id='run_github_etl',
        python_callable=run_etl
    )