import os

# Racine du projet montée dans le conteneur Airflow (voir docker-compose.yaml : ../:/opt/airflow/project)
PROJECT_DIR = "/opt/airflow/project"

# Fichiers sources générés par les simulateurs
CRM_FILE = os.path.join(PROJECT_DIR, "crm.csv")
PUBS_FILE = os.path.join(PROJECT_DIR, "publicites.csv")
LOGS_FILE = os.path.join(PROJECT_DIR, "logs_web.csv")

# Dossier de sortie de l'ETL (KPIs, données fusionnées)
OUTPUT_DIR = os.path.join(PROJECT_DIR, "data")