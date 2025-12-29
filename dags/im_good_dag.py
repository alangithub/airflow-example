from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def print_im_good():
    print("I'm good")

with DAG(
    dag_id='im_good_dag',
    description='A simple DAG to print I\'m good',
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False,
) as dag:
    good_task = PythonOperator(
        task_id='im_good_task',
        python_callable=print_im_good,
    )
