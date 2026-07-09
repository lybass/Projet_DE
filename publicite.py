import csv
import os
import random
import time
from datetime import datetime

ADS_FILE = "publicites.csv"

plateformes = [
    "Google Ads",
    "Facebook Ads",
    "Instagram Ads",
    "TikTok Ads",
    "Email Marketing",
    "LinkedIn Ads"
]

campagnes = [
    "Promo Ramadan",
    "Soldes Été",
    "Back to School",
    "Black Friday",
    "Nouvelle Collection",
    "Fête de Tabaski"
]

if not os.path.exists(ADS_FILE):
    with open(ADS_FILE,"w",newline="",encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "campagne_id",
            "nom_campagne",
            "date_diffusion",
            "plateforme",
            "budget_fcfa",
            "impressions",
            "clics",
            "conversions"
        ])

def generer_publicites(nombre_campagnes):

    campagne = 1


    for i in range(nombre_campagnes):

        impressions = random.randint(5000,50000)

        clics = random.randint(300,5000)

        conversions = random.randint(20,300)


        ligne = [

            f"CAMP{campagne:04}",

            random.choice(campagnes),

            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            random.choice(plateformes),

            random.randint(100000,1500000),

            impressions,

            clics,

            conversions

        ]


        with open(ADS_FILE,"a",newline="",encoding="utf-8") as f:
            csv.writer(f).writerow(ligne)


        print(ligne)

        campagne += 1


    print(f"{nombre_campagnes} campagnes générées.")