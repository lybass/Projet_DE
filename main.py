from crm import generer_crm
from publicite import generer_publicites
from logs_web import generer_logs
from etl_pipeline import run_etl

NB_CLIENTS = 1000
NB_CAMPAGNES = 200
NB_LOGS = 10000

def main():

    print("\t\t\t GÉNÉRATION DES DONNÉES \n")

    print("1. Génération des clients CRM...")
    generer_crm(NB_CLIENTS)

    print("2. Génération des campagnes publicitaires...")
    generer_publicites(NB_CAMPAGNES)

    print("3. Génération des logs web...")
    generer_logs(NB_LOGS)

    print("\n Génération terminée avec succès !")

    # Exécution du pipeline ETL
    run_etl()

if __name__ == "__main__":
    main()
