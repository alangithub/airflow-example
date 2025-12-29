from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def print_hello_world():
    print("hello world")

def print_im_good():
    print("I'm good")

with DAG(
    dag_id='hello_world_dag',
    description='A simple DAG to print hello world then I\'m good',
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False,
) as dag:
    hello_task = PythonOperator(
        task_id='hello_world_task',
        python_callable=print_hello_world,
    )
    
    good_task = PythonOperator(
        task_id='im_good_task',
        python_callable=print_im_good,
    )
    
    hello_task >> good_task
