import csv
import os
import random
import time
from datetime import datetime

LOG_FILE = "logs_web.csv"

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
            "ville",
            "source_trafic",
            "navigateur",
            "appareil"
        ])

session = 1

while True:

    ligne = [
        f"S{session:06}",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        random.choice(pages),
        random.randint(10,300),
        f"U{random.randint(1,5000):05}",
        random.choice(villes),
        random.choice(sources),
        random.choice(navigateurs),
        random.choice(appareils)
    ]

    with open(LOG_FILE,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow(ligne)

    print(ligne)

    session += 1
    
    # UNE MINUTE DE PAUSE ENTRE CHAQUE VISITE
    time.sleep(60)