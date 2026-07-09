# Documentation du Projet : Campagnes Marketing

## 📋 Table des matières

1. [Présentation générale](#1-présentation-générale)
2. [Architecture du projet](#2-architecture-du-projet)
3. [Génération des données](#3-génération-des-données)
4. [Pipeline ETL](#4-pipeline-etl)
5. [Description détaillée des fonctions ETL](#5-description-détaillée-des-fonctions-etl)
6. [KPIs calculés](#6-kpis-calculés)
7. [Fichiers de sortie](#7-fichiers-de-sortie)
8. [Comment exécuter le projet](#8-comment-exécuter-le-projet)
---

## 1. Présentation générale

Ce projet est un **pipeline de données marketing** qui permet de :

1. **Générer des données fictives** pour simuler l'activité d'une entreprise e-commerce sénégalaise
2. **Nettoyer et fusionner** ces données via un pipeline ETL
3. **Calculer des indicateurs de performance (KPIs)** pour analyser l'efficacité des campagnes marketing

Les données simulent une entreprise nommée **SenMarket** (site e-commerce sénégalais : `senmarket.sn`).

### Contexte métier

Une entreprise souhaite améliorer le retour sur investissement (ROI) de ses campagnes marketing. Pour cela, elle collecte des données depuis 3 sources :

| Source | Données collectées |
|--------|-------------------|
| **CRM** | Informations sur les clients (identité, localisation, historique d'interactions) |
| **Plateformes publicitaires** | Données des campagnes (budget, impressions, clics, conversions) |
| **Logs Web** | Traces de navigation des visiteurs sur le site e-commerce |

---

## 2. Architecture du projet

### Structure des fichiers

```
Projet_DE/
│
├── main.py                 # Point d'entrée : orchestre la génération + l'ETL
├── crm.py                  # Génération des données CRM (clients)
├── publicite.py            # Génération des données publicitaires (campagnes)
├── logs_web.py             # Génération des logs de navigation web
├── etl_pipeline.py         # Pipeline ETL (nettoyage, jointure, KPIs)
│
├── DOCUMENTATION.md        # Ce fichier de documentation
├── README.md               # Présentation rapide du projet
│
├── crm.csv                 # Données CRM générées (1000 clients)
├── publicites.csv          # Données publicitaires générées (200 campagnes)
├── logs_web.csv            # Logs web générés (10000 sessions)
│
├── data/                   # Dossier de sortie du pipeline ETL
│   ├── donnees_fusionnees.csv     # Les 3 sources fusionnées
│   ├── kpis_campagnes.csv         # KPIs par campagne
│   ├── kpis_sources.csv           # KPIs par source de trafic
│   ├── kpis_plateformes.csv       # KPIs par plateforme publicitaire
│   ├── kpis_pages.csv             # KPIs par catégorie de page
│   └── kpis_villes.csv            # KPIs par ville
│
└── Document de projets M1 - Data Engineering.pdf  # Sujet original du projet
```


## 3. Génération des données

### 3.1. Fichier `crm.py` — Données clients

Ce script génère **1000 clients** avec des informations personnalisées pour le contexte sénégalais.

**Colonnes produites :**

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `client_id` | Identifiant unique du client | `C00001` |
| `nom` | Nom de famille sénégalais | `Diop`, `Ndiaye`, `Fall` |
| `prenom` | Prénom | `Mamadou`, `Awa`, `Fatou` |
| `email` | Email généré automatiquement | `mamadou.diop1@gmail.com` |
| `telephone` | Numéro de téléphone sénégalais | `+221765432101` |
| `ville` | Ville du Sénégal | `Dakar`, `Thiès`, `Kaolack` |
| `historique_interactions` | Statut de la relation client | `Client fidèle`, `Prospect` |

**Interactions possibles :**

| Interaction | Catégorie associée |
|-------------|-------------------|
| Premier contact | Acquisition |
| Prospect | Acquisition |
| Ajout au panier | Conversion |
| Commande validée | Conversion |
| Achat terminé | Conversion |
| Client fidèle | Fidélisation |
| Relance commerciale | Relance |
| Réclamation | Support |

---

### 3.2. Fichier `publicite.py` — Données des campagnes

Ce script génère **200 campagnes publicitaires**.

**Colonnes produites :**

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `campagne_id` | Identifiant unique | `CAMP0001` |
| `nom_campagne` | Nom de la campagne | `Promo Ramadan` |
| `date_diffusion` | Date et heure de diffusion | `2026-07-08 22:31:17` |
| `plateforme` | Plateforme publicitaire | `Google Ads`, `Facebook Ads` |
| `budget_fcfa` | Budget en Francs CFA | `500000` |
| `impressions` | Nombre d'affichages | `25000` |
| `clics` | Nombre de clics | `1500` |
| `conversions` | Nombre de conversions (achats) | `80` |

**Campagnes disponibles :** Promo Ramadan, Soldes Été, Back to School, Black Friday, Nouvelle Collection, Fête de Tabaski

**Plateformes disponibles :** Google Ads, Facebook Ads, Instagram Ads, TikTok Ads, Email Marketing, LinkedIn Ads

---

### 3.3. Fichier `logs_web.py` — Logs de navigation

Ce script génère **10000 sessions de navigation** sur le site `senmarket.sn`.

**Colonnes produites :**

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `session_id` | Identifiant de session | `S000001` |
| `date_heure_visite` | Date et heure de la visite | `2026-07-08 22:31:17` |
| `page_visitee` | URL de la page visitée | `https://www.senmarket.sn/produit/samsung-galaxy-a56` |
| `duree_visite_secondes` | Durée en secondes | `181` |
| `utilisateur` | Identifiant anonyme | `U03873` |
| `client_id` | Référence au client CRM | `C00073` |
| `campagne_id` | Référence à la campagne publicitaire | `CAMP0104` |
| `ville` | Ville de provenance | `Matam` |
| `source_trafic` | Source d'acquisition | `Google`, `Facebook`, `Email` |
| `navigateur` | Navigateur utilisé | `Chrome`, `Firefox`, `Safari` |
| `appareil` | Type d'appareil | `Desktop`, `Mobile`, `Tablette` |

**Pages du site :** Accueil, Promotions, Catégories (Électronique, Mode, Alimentation), Produits (Samsung Galaxy A56, iPhone 15, Tecno Spark 30, Infinix Note 50), Panier, Commande, Paiement, Contact, Blog

**Sources de trafic :** Google, Facebook, Instagram, TikTok, Email, Direct, Referral, LinkedIn, Twitter, YouTube

---

## 4. Pipeline ETL

Le pipeline ETL est implémenté dans le fichier **`etl_pipeline.py`**. Il suit le cycle classique ETL (Extract, Transform, Load) avec une étape supplémentaire de calcul de KPIs.

### Vue d'ensemble du pipeline

```
┌─────────────────────────────────────────────────────────────────────┐
│                      PIPELINE ETL                                    │
│                                                                     │
│   EXTRACT           ┌──────────────┐                               │
│   ───────           │   crm.csv    │                               │
│                     │ publicites.csv│                               │
│                     │ logs_web.csv  │                               │
│                     └──────┬───────┘                               │
│                            │                                        │
│   TRANSFORM         ┌──────▼───────┐                               │
│   ─────────         │   clean_crm  │ → Doublons, formats,           │
│                     │              │   catégorisation               │
│                     ├──────────────┤                               │
│                     │clean_publicit│ → Cohérence, CTR,              │
│                     │    es        │   CPC, CPA                     │
│                     ├──────────────┤                               │
│                     │  clean_logs  │ → Pages, rebonds,              │
│                     │              │   horaires                     │
│                     └──────┬───────┘                               │
│                            │                                        │
│   JOIN              ┌──────▼───────┐                               │
│   ────              │  join_data   │ → Fusion CRM + Pubs            │
│                     │              │   + Logs (LEFT JOIN)           │
│                     └──────┬───────┘                               │
│                            │                                        │
│   KPIs              ┌──────▼───────┐                               │
│   ────              │calculate_kpis│ → 5 groupes de KPIs            │
│                     └──────┬───────┘                               │
│                            │                                        │
│   LOAD               ┌─────▼──────┐                               │
│   ────               │  export_   │ → 6 fichiers CSV                │
│                      │  results   │   dans data/                   │
│                      └────────────┘                               │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 5. Description détaillée des fonctions ETL

### 5.1. `extract()`

**Rôle :** Charger les 3 fichiers CSV en mémoire.

**Fonctionnement :**
```python
def extract() -> tuple:
    crm = pd.read_csv("crm.csv")          # Charge le fichier CRM
    pubs = pd.read_csv("publicites.csv")   # Charge le fichier publicités
    logs = pd.read_csv("logs_web.csv")     # Charge le fichier logs
    return crm, pubs, logs                 # Retourne 3 DataFrames
```

**Bibliothèque utilisée :** `pandas` (avec `pd.read_csv()`)

**Sortie :** 3 DataFrames pandas contenant respectivement les données CRM, publicitaires et logs.

---

### 5.2. `clean_crm(crm)`

**Rôle :** Nettoyer et enrichir les données CRM.

**Étapes détaillées :**

| Étape | Code | Explication |
|-------|------|-------------|
| 1. Suppression des doublons | `drop_duplicates(subset="client_id")` | Évite les clients en double (sécurité) |
| 2. Standardisation emails | `str.lower().str.strip()` | Met en minuscules et supprime les espaces |
| 3. Nettoyage téléphones | `str.replace(r"\s+", "")` | Supprime les espaces dans les numéros |
| 4. Standardisation villes | `str.strip().str.title()` | "dakar" → "Dakar", "thiès" → "Thiès" |
| 5. Catégorisation interactions | `map(INTERACTION_CATEGORIES)` | Regroupe les interactions en 4 catégories |
| 6. Colonnes binaires | `astype(int)` | Crée `est_client_fidele` (0/1), `a_achète` (0/1) |

**Nouvelles colonnes créées :**
- `categorie_interaction` : Acquisition, Conversion, Fidélisation, Relance, Support
- `est_client_fidele` : 1 si l'interaction est "Client fidèle", 0 sinon
- `a_achète` : 1 si le client a déjà effectué un achat, 0 sinon

---

### 5.3. `clean_publicites(pubs)`

**Rôle :** Nettoyer les données publicitaires et calculer les métriques dérivées.

**Étapes détaillées :**

| Étape | Code | Explication |
|-------|------|-------------|
| 1. Conversion dates | `pd.to_datetime()` | Transforme les dates en format datetime |
| 2. Suppression dates invalides | `dropna(subset=["date_diffusion"])` | Supprime les lignes avec dates erronées |
| 3. Cohérence métriques | `min(axis=1)` | Assure que conversions ≤ clics ≤ impressions |
| 4. Calcul CTR | `clics / impressions × 100` | Pourcentage de clics par rapport aux impressions |
| 5. Calcul taux conversion | `conversions / clics × 100` | Pourcentage de conversions par rapport aux clics |
| 6. Calcul CPC | `budget / clics` | Coût moyen par clic |
| 7. Calcul CPA | `budget / conversions` | Coût moyen par acquisition |

**Formules mathématiques des métriques :**

```
CTR (Click-Through Rate) = (Clics / Impressions) × 100
Taux de conversion       = (Conversions / Clics) × 100
CPC (Coût Par Clic)      = Budget / Clics
CPA (Coût Par Acquisition) = Budget / Conversions
```

**Nouvelles colonnes créées :**
- `taux_clics_ctr` : en pourcentage
- `taux_conversion` : en pourcentage
- `cout_par_clic_cpc` : en FCFA
- `cout_par_acquisition_cpa` : en FCFA

---

### 5.4. `clean_logs(logs)`

**Rôle :** Nettoyer et enrichir les logs de navigation web.

**Étapes détaillées :**

| Étape | Code | Explication |
|-------|------|-------------|
| 1. Conversion dates | `pd.to_datetime()` | Transforme les dates en format datetime |
| 2. Suppression dates invalides | `dropna()` | Supprime les logs avec dates erronées |
| 3. Filtrage durées | `(durée >= 1) & (durée <= 3600)` | Garde les sessions entre 1s et 1h |
| 4. Extraction jour/heure | `.dt.date` et `.dt.hour` | Crée `date_visite` et `heure_visite` |
| 5. Catégorisation pages | Application d'un dictionnaire | Classe chaque URL en catégorie |
| 6. Détection rebonds | `(durée < 30).astype(int)` | 1 si visite < 30 secondes |
| 7. Tranche horaire | Fonction conditionnelle | Matin, Après-midi, Soirée, Nuit |

**Catégories de pages :**

| URL contient | Catégorie |
|-------------|-----------|
| `accueil` | Accueil |
| `promotions` | Promotions |
| `categories/` | Catégorie |
| `produit/` | Produit |
| `panier` | Panier |
| `commande` | Commande |
| `paiement` | Paiement |
| `contact` | Contact |
| `blog` | Blog |

**Tranches horaires :**

| Heure | Tranche |
|-------|---------|
| 6h - 12h | Matin |
| 12h - 18h | Après-midi |
| 18h - 22h | Soirée |
| 22h - 6h | Nuit |

**Nouvelles colonnes créées :**
- `date_visite` : date uniquement (sans heure)
- `heure_visite` : heure uniquement (0-23)
- `categorie_page` : catégorie de la page visitée
- `est_rebond` : 1 si session < 30s, 0 sinon
- `tranche_horaire` : Matin, Après-midi, Soirée, Nuit

---

### 5.5. `join_data(crm, pubs, logs)`

**Rôle :** Fusionner les 3 sources de données en un seul tableau.

**Comment ça marche :**

```python
# Étape 1 : Logs + CRM
merged = logs.merge(crm, on="client_id", how="left")
# → Chaque session est enrichie avec les infos du client

# Étape 2 : Résultat + Publicités
merged = merged.merge(pubs, on="campagne_id", how="left")
# → Chaque session est enrichie avec les métriques de la campagne
```

**Type de jointure :** `LEFT JOIN` (toutes les sessions sont conservées, même si le client ou la campagne n'existe pas)

**Résultat :** Un DataFrame de 10 000 lignes (1 ligne par session) avec **36 colonnes**.

---

### 5.6. `calculate_kpis(merged, pubs_cleaned)`

**Rôle :** Calculer tous les indicateurs de performance à partir des données fusionnées.

#### Groupe 1 : KPIs par campagne

Calculés à partir des données publicitaires enrichies avec les statistiques des logs.

| KPI | Formule | Description |
|-----|---------|-------------|
| Visites totales | `COUNT(session_id)` | Nombre total de visites générées par la campagne |
| Visiteurs uniques | `NUNIQUE(client_id)` | Nombre de clients distincts ayant visité |
| Durée moyenne visite | `AVG(duree_visite_secondes)` | Temps moyen passé sur le site (en secondes) |
| Taux de rebond | `AVG(est_rebond) × 100` | Pourcentage de visiteurs partis en < 30s |
| Visites par client | visites_totales / visiteurs_uniques | Engagement moyen par client |
| **ROI estimé** | `(conversions × 25000 - budget) / budget × 100` | Retour sur investissement estimé |

**Le ROI estimé** suppose qu'une conversion (achat) rapporte en moyenne **25 000 FCFA** à l'entreprise.

```
Exemple : Campagne avec 80 conversions et 500 000 FCFA de budget
ROI = (80 × 25000 - 500000) / 500000 × 100
ROI = (2000000 - 500000) / 500000 × 100
ROI = 300 %
→ La campagne a rapporté 3 fois son budget
```

#### Groupe 2 : KPIs par source de trafic

| KPI | Description |
|-----|-------------|
| Visites | Nombre total de sessions par source |
| Visiteurs uniques | Nombre de clients distincts |
| Durée moyenne | Temps moyen passé sur le site |
| Taux de rebond | Pourcentage de départs rapides |
| Pages produit | Nombre de visites sur des pages produit |
| Pages panier/commande | Nombre de visites sur des pages d'achat |
| Taux de conversion estimé | (pages panier/commande / visites) × 100 |

#### Groupe 3 : KPIs par plateforme publicitaire

| KPI | Description |
|-----|-------------|
| Campagnes | Nombre de campagnes diffusées sur la plateforme |
| Budget total | Somme des budgets alloués |
| Impressions totales | Somme des impressions |
| Clics totaux | Somme des clics |
| Conversions totales | Somme des conversions |
| CTR moyen | Moyenne des CTR des campagnes |
| Taux conversion moyen | Moyenne des taux de conversion |
| CPC moyen | Coût moyen par clic |
| CPA moyen | Coût moyen par acquisition |

#### Groupe 4 : KPIs par catégorie de page

| KPI | Description |
|-----|-------------|
| Visites | Nombre de visites pour cette catégorie de page |
| Visiteurs uniques | Nombre de clients distincts |
| Durée moyenne | Temps moyen passé |
| Taux de rebond | Pourcentage de départs rapides |
| % des visites | Part de cette catégorie dans le total des visites |

#### Groupe 5 : KPIs par ville

| KPI | Description |
|-----|-------------|
| Visites | Nombre de visites provenant de cette ville |
| Visiteurs uniques | Nombre de clients distincts |
| Durée moyenne | Temps moyen passé (tri décroissant par visites) |

---

### 5.7. `export_results(merged, kpis)`

**Rôle :** Sauvegarder tous les résultats dans le dossier `data/`.

**Fichiers exportés :**

| Fichier | Contenu | Utilité |
|---------|---------|---------|
| `donnees_fusionnees.csv` | Les 3 sources fusionnées (10 000 lignes) | Analyse exploratoire, data mining |
| `kpis_campagnes.csv` | KPIs par campagne | Identifier les campagnes les plus performantes |
| `kpis_sources.csv` | KPIs par source de trafic | Optimiser le budget marketing par canal |
| `kpis_plateformes.csv` | KPIs par plateforme | Comparer l'efficacité des plateformes |
| `kpis_pages.csv` | KPIs par catégorie de page | Comprendre le comportement des visiteurs |
| `kpis_villes.csv` | KPIs par ville | Analyse géographique du trafic |

---

### 5.8. `run_etl()`

**Rôle :** Fonction principale qui orchestre l'exécution complète du pipeline.

```python
def run_etl():
    # 1. Extraction
    crm, pubs, logs = extract()
    
    # 2. Nettoyage
    crm_clean = clean_crm(crm)
    pubs_clean = clean_publicites(pubs)
    logs_clean = clean_logs(logs)
    
    # 3. Jointure
    merged = join_data(crm_clean, pubs_clean, logs_clean)
    
    # 4. Calcul des KPIs
    kpis = calculate_kpis(merged, pubs_clean)
    
    # 5. Export
    export_results(merged, kpis)
```

C'est cette fonction qui est appelée depuis `main.py`.

---

## 6. KPIs calculés

### Récapitulatif de tous les KPIs

| KPI | Formule | Unité | Interprétation |
|-----|---------|-------|----------------|
| **CTR** | clics / impressions × 100 | % | Plus c'est élevé, plus l'annonce est attractive |
| **Taux de conversion** | conversions / clics × 100 | % | Mesure l'efficacité à transformer un clic en achat |
| **CPC** | budget / clics | FCFA | Coût de chaque clic (faible = bon) |
| **CPA** | budget / conversions | FCFA | Coût pour acquérir un client (faible = bon) |
| **ROI** | (revenu - budget) / budget × 100 | % | Rentabilité de la campagne (> 0 = rentable) |
| **Taux de rebond** | sessions < 30s / total × 100 | % | Faible = les visiteurs sont engagés |
| **Visites par client** | visites / visiteurs uniques | nombre | Engagement client (élevé = bon) |
| **Taux de conversion estimé** | pages achat / visites × 100 | % | Estimation du taux de conversion par source |

### Objectifs marketing typiques

| KPI | Objectif |
|-----|----------|
| CTR | > 5% |
| Taux de conversion | > 3% |
| CPC | Aussi bas que possible |
| CPA | Inférieur à la valeur client |
| ROI | > 100% (la campagne rapporte plus qu'elle ne coûte) |
| Taux de rebond | < 40% |

---

## 7. Fichiers de sortie

### Schéma des fichiers générés dans `data/`

#### `donnees_fusionnees.csv`
36 colonnes combinant toutes les informations des 3 sources.

**Extrait :**
```
session_id,date_heure_visite,page_visitee,duree_visite_secondes,
utilisateur,client_id,campagne_id,ville_visite,source_trafic,
navigateur,appareil,date_visite,heure_visite,categorie_page,
est_rebond,tranche_horaire,nom_client,prenom_client,email,
telephone,ville_client,historique_interactions,
categorie_interaction,est_client_fidele,a_achète,
nom_campagne,date_diffusion_campagne,plateforme_pub,
budget_fcfa,impressions,clics,conversions,taux_clics_ctr,
taux_conversion,cout_par_clic_cpc,cout_par_acquisition_cpa
```

#### `kpis_campagnes.csv`
17 colonnes par campagne :
`campagne_id`, `nom_campagne`, `date_diffusion`, `plateforme`, `budget_fcfa`,
`impressions`, `clics`, `conversions`, `taux_clics_ctr`, `taux_conversion`,
`cout_par_clic_cpc`, `cout_par_acquisition_cpa`, `visites_totales`,
`visites_uniques`, `duree_moyenne_visite`, `taux_rebond`,
`visites_par_client`, `roi_estime`

#### `kpis_sources.csv`
8 colonnes par source de trafic :
`source_trafic`, `visites`, `visiteurs_uniques`, `duree_moyenne`,
`taux_rebond`, `pages_categorie_produit`, `pages_panier_commande`,
`taux_conversion_estime`

#### `kpis_plateformes.csv`
10 colonnes par plateforme :
`plateforme`, `campagnes`, `budget_total`, `impressions_total`,
`clics_total`, `conversions_total`, `ctr_moyen`, `taux_conversion_moyen`,
`cpc_moyen`, `cpa_moyen`

#### `kpis_pages.csv`
6 colonnes par catégorie de page :
`categorie_page`, `visites`, `visiteurs_uniques`, `duree_moyenne`,
`taux_rebond`, `pourcentage_visites`

#### `kpis_villes.csv`
4 colonnes par ville :
`ville_visite`, `visites`, `visiteurs_uniques`, `duree_moyenne`

---

## 8. Comment exécuter le projet

### Prérequis

- Python 3
- Bibliothèques : pandas, numpy, faker

### Installation

```bash
# Se placer dans le dossier du projet
cd Projet_DE

# Activer l'environnement virtuel (optionnel mais recommandé)
source venv/bin/activate

# Installer les dépendances
pip install pandas numpy faker
```

### Exécution complète (génération + ETL)

```bash
python3 main.py
```

### Exécution de l'ETL seul (si les CSV existent déjà)

```bash
python3 etl_pipeline.py
```

### Exécution étape par étape

```bash
# 1. Générer les données
python3 -c "
from crm import generer_crm
generer_crm(1000)
"
python3 -c "
from publicite import generer_publicites
generer_publicites(200)
"
python3 -c "
from logs_web import generer_logs
generer_logs(10000)
"

# 2. Lancer le pipeline ETL
python3 etl_pipeline.py
```

### Nettoyage des données

```bash
# Supprimer tous les fichiers générés
rm -f crm.csv publicites.csv logs_web.csv
rm -f data/*.csv
```

---

## 9. Stack technique

| Technologie | Version | Rôle |
|-------------|---------|------|
| **Python 3** | 3.14 | Langage de programmation principal |
| **pandas** | 3.0.3 | Manipulation et analyse de données (DataFrames) |
| **numpy** | 2.5.1 | Calculs numériques (vectorisation, conditions) |
| **Faker** | - | Génération de données fictives réalistes (locale `fr_FR`) |
| **CSV** | - | Format de stockage des données (lisible, universel) |

### Pourquoi ces choix ?

| Choix | Raison |
|-------|--------|
| **pandas** | Standard de l'industrie pour la manipulation de données tabulaires en Python. Syntaxe simple et puissante. |
| **numpy** | Calculs numériques rapides (utilisé ici pour les conditions `np.where` et les divisions avec gestion des divisions par zéro). |
| **Faker** | Génération de données fictives réalistes avec support de la locale française (`fr_FR`). |
| **CSV** | Format universel, lisible par Excel, pandas, et la plupart des outils de data. |
| **Python 3** | Langage le plus utilisé en data engineering, grande communauté, nombreuses bibliothèques. |

---

## Annexe : Améliorations possibles

- **Base de données** : Remplacer les CSV par PostgreSQL ou MySQL
- **Orchestrateur** : Ajouter Apache Airflow ou Prefect pour planifier les exécutions
- **Streaming** : Utiliser Apache Kafka pour un traitement en temps réel
- **Dashboard** : Créer un tableau de bord interactif avec Streamlit, Plotly Dash ou Power BI
- **Tests unitaires** : Ajouter des tests pour chaque fonction du pipeline
- **Logging** : Remplacer les `print()` par un système de logs structurés
- **Configuration** : Externaliser les paramètres (chemins, seuils, etc.) dans un fichier de configuration
- **Docker** : Containeriser l'application pour faciliter le déploiement

