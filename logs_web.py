import csv
import os
import random
import time
from datetime import datetime

LOG_FILE = "logs_web.csv"

def charger_ids(fichier, colonne):
    ids = []

    if not os.path.exists(fichier):
        return ids

    with open(fichier, "r", encoding="utf-8") as f:
        lecteur = csv.DictReader(f)

        for ligne in lecteur:
            ids.append(ligne[colonne])

    return ids

pages = [
    "https://www.senmarket.sn/",
    "https://www.senmarket.sn/accueil",
    "https://www.senmarket.sn/promotions",
    "https://www.senmarket.sn/categories/electronique",
    "https://www.senmarket.sn/categories/mode",
    "https://www.senmarket.sn/categories/alimentation",
    "https://www.senmarket.sn/produit/samsung-galaxy-a56",
    "https://www.senmarket.sn/produit/iphone-15",
    "https://www.senmarket.sn/produit/tecno-spark-30",
    "https://www.senmarket.sn/produit/infinix-note-50",
    "https://www.senmarket.sn/panier",
    "https://www.senmarket.sn/commande",
    "https://www.senmarket.sn/paiement",
    "https://www.senmarket.sn/contact",
    "https://www.senmarket.sn/blog"
]

villes = [
    "Dakar","Thiès","Saint-Louis","Kaolack",
    "Ziguinchor","Touba","Mbour","Tambacounda","Tivaoune",
    "Diourbel","Fatick","Kolda","Louga","Matam","Sédhiou","Kédougou"  
]

sources = [
    "Google",
    "Facebook",
    "Instagram",
    "TikTok",
    "Email",
    "Direct",
    "Referral",
    "LinkedIn",
    "Twitter",
    "YouTube"
]

navigateurs = [
    "Chrome",
    "Firefox",
    "Edge",
    "Safari",
    "Opera",
    "Brave",
    "Vivaldi",
    "Internet Explorer",
    "Samsung Internet",
    "UC Browser"
]

appareils = [
    "Desktop",
    "Mobile",
    "Tablette",
    "Smart TV",
    "Console de jeu",
    "Assistant vocal",
    "Montre connectée",
    "Lecteur d'ebook",
    "Caméra de sécurité",
    "Appareil photo numérique"
]

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "session_id",
            "date_heure_visite",
            "page_visitee",
            "duree_visite_secondes",
            "utilisateur",
            "client_id",
            "campagne_id",
            "ville",
            "source_trafic",
            "navigateur",
            "appareil"
        ])
        

def generer_logs(nombre_logs):

    clients = charger_ids("crm.csv", "client_id")
    campagnes = charger_ids("publicites.csv", "campagne_id")

    session = 1


    for i in range(nombre_logs):

        ligne = [
            f"S{session:06}",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            random.choice(pages),
            random.randint(10,300),
            f"U{random.randint(1,5000):05}",
            random.choice(clients),
            random.choice(campagnes),
            random.choice(villes),
            random.choice(sources),
            random.choice(navigateurs),
            random.choice(appareils)
        ]


        with open(LOG_FILE,"a",newline="",encoding="utf-8") as f:
            csv.writer(f).writerow(ligne)


        print(ligne)

        session += 1


    print(f"{nombre_logs} logs générés.")