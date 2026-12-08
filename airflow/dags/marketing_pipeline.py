import sys
import os

sys.path.append("/opt/airflow/config")
sys.path.append("/opt/airflow/project")

from airflow import DAG
from airflow.operators.python import PythonOperator

from default_args import default_args
from paths import PROJECT_DIR


def task_generer_crm(**kwargs):
    os.chdir(PROJECT_DIR)
    from crm import generer_crm
    generer_crm(50)


def task_generer_publicites(**kwargs):
    os.chdir(PROJECT_DIR)
    from publicite import generer_publicites
    generer_publicites(6)


def task_generer_logs(**kwargs):
    os.chdir(PROJECT_DIR)
    from logs_web import generer_logs
    generer_logs(200)


def task_run_etl(**kwargs):
    os.chdir(PROJECT_DIR)
    from etl_pipeline import run_etl
    run_etl()


with DAG(
    dag_id="marketing_pipeline",
    default_args=default_args,
    description="Génération CRM/pubs/logs web + ETL + KPIs campagnes marketing",
    schedule="*/10 * * * *",   # à ajuster selon vos besoins
    catchup=False,
    tags=["marketing", "etl"],
) as dag:

    generer_crm_task = PythonOperator(
        task_id="generer_crm",
        python_callable=task_generer_crm,
    )

    generer_pubs_task = PythonOperator(
        task_id="generer_publicites",
        python_callable=task_generer_publicites,
    )

    generer_logs_task = PythonOperator(
        task_id="generer_logs_web",
        python_callable=task_generer_logs,
    )

    etl_task = PythonOperator(
        task_id="run_etl",
        python_callable=task_run_etl,
    )

    [generer_crm_task, generer_pubs_task] >> generer_logs_task >> etl_task