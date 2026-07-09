import csv
import os
import random
import time
from faker import Faker

fake = Faker("fr_FR")

CRM_FILE = "crm.csv"

prenoms = [
    "Mamadou","Awa","Fatou","Cheikh",
    "Ibrahima","Moussa","Mariama",
    "Seynabou","Astou","Khadija","Seydina"
]

noms = [
    "Diop","Ndiaye","Fall","Sarr",
    "Ba","Sow","Gueye","Diallo",
    "Pouye","Faye","Mbaye","Sy"
]

villes = [
    "Dakar","Thiès","Kaolack",
    "Saint-Louis","Touba",
    "Ziguinchor","Mbour"
]

interactions = [
    "Premier contact",
    "Prospect",
    "Ajout au panier",
    "Commande validée",
    "Client fidèle",
    "Relance commerciale",
    "Réclamation",
    "Achat terminé"
]

if not os.path.exists(CRM_FILE):
    with open(CRM_FILE,"w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow([
            "client_id",
            "nom",
            "prenom",
            "email",
            "telephone",
            "ville",
            "historique_interactions"
        ])

def generer_crm(nombre_clients):

    client = 1

    for i in range(nombre_clients):

        prenom = random.choice(prenoms)
        nom = random.choice(noms)

        ligne = [

            f"C{client:05}",

            nom,

            prenom,

            f"{prenom.lower()}.{nom.lower()}{client}@gmail.com",

            f"+2217{random.randint(0,8)}{random.randint(1000000,9999999)}",

            random.choice(villes),

            random.choice(interactions)

        ]

        with open(CRM_FILE,"a",newline="",encoding="utf-8") as f:
            csv.writer(f).writerow(ligne)

        print(ligne)

        client += 1


    print(f"{nombre_clients} clients générés.")