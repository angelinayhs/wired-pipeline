from datetime import datetime
import requests
import sys

PROJECT_ROOT = "/Users/angelinaharlitasari/Documents/SMT 4/INFRA BIG DATA/PRAKTIKUM/L0224001_A_Responsi1_IPDB"
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from airflow import DAG
from airflow.operators.python import PythonOperator

from app.db import init_db, insert_articles
from app.transform import clean_articles

API_URL = "http://127.0.0.1:8000/articles"

def create_table():
    init_db()

def fetch_transform_load():
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    articles = response.json()
    cleaned_articles = clean_articles(articles)
    insert_articles(cleaned_articles)

with DAG(
    dag_id="wired_pipeline",
    start_date=datetime(2026, 4, 22),
    schedule="@daily",
    catchup=False
) as dag:

    task_create_table = PythonOperator(
        task_id="create_table",
        python_callable=create_table
    )

    task_fetch_transform_load = PythonOperator(
        task_id="fetch_transform_load",
        python_callable=fetch_transform_load
    )

    task_create_table >> task_fetch_transform_load