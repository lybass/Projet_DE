# 🚀 Projet_DE — Pipeline Data Engineering pour l'analyse des campagnes marketing

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Computing-013243?logo=numpy)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)
![MinIO](https://img.shields.io/badge/MinIO-Object%20Storage-C72E49)
![Status](https://img.shields.io/badge/Status-Educational%20Project-orange)

**Projet de Data Engineering : conception d'un pipeline ETL permettant de générer, collecter, nettoyer, transformer, fusionner et analyser des données marketing provenant de plusieurs sources.**

---

## 📌 1. Présentation du projet

### 1.1 Contexte

Dans le commerce électronique, les entreprises utilisent plusieurs outils pour suivre leurs clients, leurs campagnes publicitaires et le comportement des visiteurs sur leurs sites Web.

Ces informations sont généralement réparties dans différentes sources de données :

- Les systèmes CRM pour la gestion des clients.
- Les plateformes publicitaires pour le suivi des campagnes.
- Les journaux Web pour analyser le comportement des visiteurs.

L'exploitation de ces données séparées rend difficile l'évaluation globale des performances marketing.

Ce projet propose de mettre en place une chaîne de traitement de données permettant de centraliser ces informations, de les nettoyer, de les enrichir et de produire des indicateurs de performance.

### 1.2 Objectif général

Développer une plateforme de traitement de données marketing basée sur une architecture ETL (Extract, Transform, Load), capable de :

- Générer des données clients, publicitaires et Web.
- Extraire les données depuis plusieurs fichiers CSV.
- Nettoyer et standardiser les données.
- Identifier et traiter les valeurs manquantes et les doublons.
- Fusionner les différentes sources de données.
- Calculer des indicateurs de performance marketing (KPIs).
- Exporter les résultats dans des fichiers CSV.
- Préparer une architecture de stockage objet avec MinIO.

### 1.3 Cas d'utilisation

Le projet simule l'activité d'une boutique e-commerce fictive appelée **SenMarket**.

L'entreprise souhaite répondre à plusieurs questions :

- Quelles campagnes publicitaires génèrent le plus de conversions ?
- Quelle plateforme publicitaire est la plus performante ?
- Quelle source de trafic attire le plus de visiteurs ?
- Quelles villes génèrent le plus de trafic ?
- Quelles pages Web intéressent le plus les visiteurs ?
- Quel est le coût moyen d'acquisition d'un client ?
- Quel est le retour sur investissement estimé des campagnes ?

---

## 🏗️ 2. Architecture générale

Le projet repose sur une chaîne de traitement organisée autour de trois sources de données et d'un pipeline ETL.

### 2.1 Architecture logique

```text
             SOURCES DE DONNÉES
                     |
        +------------+------------+
        |            |            |
        v            v            v
      CRM        PUBLICITÉS    LOGS WEB
   crm.csv     publicites.csv logs_web.csv
        |            |            |
        +------------+------------+
                     |
                     v
              EXTRACTION
                     |
                     v
             TRANSFORMATION
        - Nettoyage des données
        - Suppression des doublons
        - Normalisation
        - Conversion des dates
        - Validation des données
                     |
                     v
                JOINTURES
        - Données CRM + Logs Web
        - Campagnes + Logs Web
                     |
                     v
             CALCUL DES KPIs
        - Campagnes
        - Sources de trafic
        - Plateformes
        - Pages Web
        - Villes
                     |
                     v
               EXPORTATION
                     |
                     v
               DOSSIER data/
        - Données fusionnées
        - KPIs marketing
                     |
                     v
            STOCKAGE MINIO
        Architecture cible :
          Bronze / Silver / Gold
```

**Remarque :** le pipeline ETL produit les fichiers CSV. MinIO est prévu comme composant complémentaire de stockage objet et possède un client Python dédié.

---

## 🛠️ 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Pandas | Manipulation et transformation des données |
| NumPy | Calculs numériques |
| Faker | Génération de données fictives |
| CSV | Format des données sources et résultats |
| Docker | Conteneurisation |
| Docker Compose | Démarrage des services |
| MinIO | Stockage objet compatible S3 |
| Git / GitHub | Gestion de versions et partage du code |

---

## 📂 4. Structure du projet

```text
Projet_DE/
│
├── data/
│   └── Résultats du pipeline ETL
│
├── DOCUMENTATION.md
│
├── Document de projets M1 - Data Engineering.pdf
│
├── crm.py
├── crm.csv
│
├── publicite.py
├── publicites.csv
│
├── logs_web.py
├── logs_web.csv
│
├── etl_pipeline.py
│
├── main.py
│
├── minio_client.py
│
├── docker-compose.yml
│
└── README.md
```

### Rôle des principaux fichiers

| Fichier | Description |
|---|---|
| `main.py` | Point d'entrée principal du projet |
| `crm.py` | Génération des données clients |
| `publicite.py` | Génération des campagnes publicitaires |
| `logs_web.py` | Génération des journaux de navigation |
| `etl_pipeline.py` | Extraction, nettoyage, fusion et calcul des KPIs |
| `minio_client.py` | Connexion et opérations de stockage dans MinIO |
| `docker-compose.yml` | Configuration du service MinIO |
| `DOCUMENTATION.md` | Documentation technique complémentaire |

---

## 📊 5. Sources de données

Le projet utilise trois sources principales de données simulées.

### 5.1 Données CRM

Le fichier `crm.py` génère environ 1 000 clients fictifs.

Fichier produit : `crm.csv`

Principales informations :

| Colonne | Description |
|---|---|
| `client_id` | Identifiant unique du client |
| `nom` | Nom du client |
| `prenom` | Prénom |
| `email` | Adresse électronique |
| `telephone` | Numéro de téléphone |
| `ville` | Ville du client |
| `historique_interactions` | Historique des interactions |

**Objectif :** disposer d'une base de clients permettant d'enrichir les données de navigation et d'étudier le comportement des utilisateurs.

### 5.2 Données publicitaires

Le fichier `publicite.py` génère environ 200 campagnes publicitaires.

Fichier produit : `publicites.csv`

Principales informations :

| Colonne | Description |
|---|---|
| `campagne_id` | Identifiant de la campagne |
| `nom_campagne` | Nom de la campagne |
| `date_diffusion` | Date de diffusion |
| `plateforme` | Plateforme publicitaire |
| `budget_fcfa` | Budget de la campagne |
| `impressions` | Nombre d'impressions |
| `clics` | Nombre de clics |
| `conversions` | Nombre de conversions |

**Objectif :** mesurer les performances des campagnes publicitaires et comparer leur efficacité.

### 5.3 Journaux de navigation Web

Le fichier `logs_web.py` génère environ 10 000 sessions de navigation.

Fichier produit : `logs_web.csv`

Principales informations :

| Colonne | Description |
|---|---|
| `session_id` | Identifiant de session |
| `date_heure_visite` | Date et heure de visite |
| `page_visitee` | Page consultée |
| `duree_visite_secondes` | Durée de navigation |
| `utilisateur` | Identifiant ou nom de l'utilisateur |
| `client_id` | Référence du client |
| `campagne_id` | Référence de la campagne |
| `ville` | Ville de connexion |
| `source_trafic` | Origine du trafic |
| `navigateur` | Navigateur utilisé |
| `appareil` | Type d'appareil |

**Objectif :** comprendre le comportement des visiteurs et analyser les performances du trafic Web.

---

## ⚙️ 6. Fonctionnement du pipeline ETL

Le fichier `etl_pipeline.py` centralise le traitement des données.

ETL signifie :

- **Extract :** extraire les données.
- **Transform :** transformer et nettoyer les données.
- **Load :** charger ou exporter les résultats.

### 6.1 Extraction — Extract

Le pipeline lit les trois fichiers CSV :

```python
crm.csv
publicites.csv
logs_web.csv
```

Les fichiers sont chargés dans des DataFrames Pandas pour faciliter leur manipulation.

### 6.2 Transformation — Transform

Cette étape permet de garantir la qualité et la cohérence des données.

**Nettoyage CRM :**

- Suppression des doublons.
- Normalisation des adresses e-mail.
- Normalisation des numéros de téléphone.
- Standardisation des villes.
- Création de variables permettant de caractériser les clients.

**Nettoyage des campagnes publicitaires :**

- Conversion des dates.
- Vérification des métriques.
- Contrôle de cohérence entre impressions, clics et conversions.
- Calcul du CTR, CPC, CPA et taux de conversion.

**Nettoyage des logs Web :**

- Conversion des dates.
- Filtrage des durées de visite non plausibles.
- Extraction de la date et de l'heure.
- Catégorisation des pages.
- Identification des sessions avec rebond.
- Création de tranches horaires.

### 6.3 Jointure des données — Join

Le pipeline enrichit les données de navigation grâce aux informations CRM et aux campagnes publicitaires.

Deux jointures principales sont réalisées :

1. Jointure entre les logs Web et les données CRM à partir de `client_id`.
2. Jointure entre les données obtenues et les campagnes publicitaires à partir de `campagne_id`.

Une jointure de type LEFT JOIN permet de conserver les sessions de navigation même lorsqu'une information correspondante est absente.

### 6.4 Calcul des indicateurs — KPIs

Les indicateurs sont calculés selon plusieurs dimensions :

- Campagnes publicitaires.
- Sources de trafic.
- Plateformes publicitaires.
- Catégories de pages.
- Villes.

### 6.5 Chargement et exportation — Load

Les résultats sont exportés dans le dossier `data/`.

Cette étape permet de conserver les données fusionnées et les différents rapports analytiques au format CSV.

---

## 📈 7. Indicateurs de performance marketing (KPIs)

Le projet calcule plusieurs indicateurs permettant d'évaluer les campagnes.

| Indicateur | Formule | Interprétation |
|---|---|---|
| CTR | (Clics / Impressions) × 100 | Attractivité des publicités |
| Taux de conversion | (Conversions / Clics) × 100 | Efficacité des campagnes |
| CPC | Budget / Clics | Coût moyen d'un clic |
| CPA | Budget / Conversions | Coût d'acquisition d'une conversion |
| ROI estimé | ((Revenu - Budget) / Budget) × 100 | Rentabilité estimée |
| Taux de rebond | (Sessions de moins de 30 s / Sessions totales) × 100 | Part des visites très courtes |

**Hypothèse de calcul du revenu :**

Pour cette simulation, le revenu estimé est calculé à partir d'une valeur conventionnelle de 25 000 FCFA par conversion.

```python
revenu_estime = conversions * 25000

roi = ((revenu_estime - budget) / budget) * 100
```

Cette hypothèse est utilisée uniquement à des fins pédagogiques. Elle ne représente pas nécessairement le revenu réel d'une entreprise.

---

## 📁 8. Fichiers de sortie

Après exécution du pipeline, les résultats sont enregistrés dans `data/`.

| Fichier | Contenu |
|---|---|
| `donnees_fusionnees.csv` | Données CRM, publicités et logs Web fusionnées |
| `kpis_campagnes.csv` | Performances par campagne |
| `kpis_sources.csv` | Performances par source de trafic |
| `kpis_plateformes.csv` | Performances par plateforme |
| `kpis_pages.csv` | Performances par catégorie de page |
| `kpis_villes.csv` | Performances par ville |

---

## 🪣 9. Stockage des données avec MinIO

Le projet contient un client Python `minio_client.py` et une configuration Docker Compose pour utiliser MinIO.

MinIO est un système de stockage objet compatible avec l'API Amazon S3.

Il permet de stocker des fichiers et des objets de manière organisée.

### Architecture Medallion envisagée

Le client MinIO prévoit une organisation en trois niveaux :

**Bronze : données brutes**

Conservation des données telles qu'elles sont reçues :

- CRM brut.
- Campagnes publicitaires brutes.
- Logs Web bruts.

**Silver : données nettoyées**

Conservation des données après nettoyage et standardisation.

**Gold : données prêtes pour l'analyse**

Conservation des données fusionnées et des indicateurs calculés.

### Démarrage de MinIO

Prérequis : Docker Desktop doit être installé et démarré.

À la racine du projet :

```bash
docker compose up -d
```

Console Web MinIO :

http://localhost:9001

Configuration locale définie dans le fichier Compose :

```text
Utilisateur : admin
Mot de passe : password
```

API MinIO :

http://localhost:9000

**Sécurité :** ces identifiants sont uniquement des valeurs de démonstration. Pour un déploiement réel, il faut utiliser des identifiants forts et des variables d'environnement.

Le démarrage de MinIO ne signifie pas que les résultats ETL y sont automatiquement chargés : cette intégration doit être exécutée et vérifiée via le client Python.

---

## 💻 10. Installation et configuration

### 10.1 Prérequis

Avant de commencer, installer :

- Python 3.10 ou supérieur.
- Git.
- Visual Studio Code (recommandé).
- Docker Desktop (pour MinIO).

### 10.2 Cloner le projet

```bash
git clone https://github.com/lybass/Projet_DE.git
```

Entrer dans le dossier :

```bash
cd Projet_DE
```

### 10.3 Créer un environnement virtuel

Sous Windows PowerShell :

```powershell
python -m venv venv
```

Activer l'environnement :

```powershell
.\venv\Scripts\Activate.ps1
```

Sous Linux ou macOS :

```bash
source venv/bin/activate
```

### 10.4 Installer les dépendances

```bash
python -m pip install --upgrade pip
pip install pandas numpy faker minio
```

La bibliothèque `minio` est nécessaire pour utiliser le client de stockage. Les dépendances du pipeline principal sont notamment Pandas, NumPy et Faker.

---

## ▶️ 11. Exécution du projet

### 11.1 Lancer le pipeline complet

À la racine du projet :

```bash
python main.py
```

Cette commande exécute les opérations suivantes :

1. Génération des données CRM.
2. Génération des campagnes publicitaires.
3. Génération des logs Web.
4. Lancement du pipeline ETL.
5. Nettoyage des données.
6. Fusion des sources.
7. Calcul des indicateurs.
8. Exportation des résultats.

### 11.2 Exécuter uniquement le pipeline ETL

Si les fichiers CSV sources existent déjà :

```bash
python etl_pipeline.py
```

### 11.3 Vérifier les résultats

Après l'exécution, vérifier le contenu du dossier :

```text
data/
```

Les fichiers de résultats doivent être présents dans ce dossier.

---

## 🔍 12. Exemple de scénario d'utilisation

Imaginons que SenMarket lance plusieurs campagnes publicitaires.

Après la génération des données et l'exécution du pipeline, l'équipe marketing peut étudier :

- La campagne ayant généré le plus de conversions.
- La plateforme ayant le meilleur CTR.
- La ville présentant le plus grand nombre de sessions.
- La source de trafic ayant le meilleur taux de conversion.
- Le coût moyen d'acquisition des conversions.

Les fichiers CSV produits peuvent ensuite être exploités avec des outils de Business Intelligence comme Power BI pour construire des tableaux de bord.

---

## 🎯 13. Compétences développées

Ce projet permet de mettre en pratique plusieurs compétences en Data Engineering :

- Génération et collecte de données.
- Manipulation de données avec Python et Pandas.
- Conception de pipelines ETL.
- Nettoyage et validation de données.
- Jointures entre plusieurs sources.
- Calcul d'indicateurs analytiques.
- Manipulation de fichiers CSV.
- Stockage objet avec MinIO.
- Conteneurisation avec Docker.
- Gestion de versions avec Git et GitHub.

---

## 🚀 14. Perspectives d'amélioration

Plusieurs améliorations peuvent être envisagées pour faire évoluer le projet vers une architecture Data Engineering plus complète.

| Amélioration | Objectif |
|---|---|
| Apache Airflow | Automatiser et planifier les pipelines |
| Apache Spark | Traiter de grands volumes de données |
| Apache Kafka | Mettre en place un traitement en temps réel |
| PostgreSQL | Centraliser les données structurées |
| dbt | Organiser et tester les transformations SQL |
| Power BI | Créer des tableaux de bord interactifs |
| Great Expectations | Renforcer les contrôles de qualité |
| CI/CD | Automatiser les tests et les déploiements |

---

## 📚 15. Documentation complémentaire

- [Documentation Python](https://docs.python.org/3/)
- [Documentation Pandas](https://pandas.pydata.org/docs/)
- [Documentation NumPy](https://numpy.org/doc/)
- [Documentation Docker](https://docs.docker.com/)
- [Documentation MinIO](https://min.io/docs/minio/linux/index.html)
- [Documentation Git](https://git-scm.com/doc)

Documentation technique du projet : [`DOCUMENTATION.md`](DOCUMENTATION.md).

---

## 👨‍💻 16. Auteur et dépôt

**Auteur :** Lybass Pouye

**Domaine :** Data Engineering, Big Data et Intelligence Artificielle.

**Formation :** Master 2 en Intelligence Artificielle et Ingénierie Logicielle — École Polytechnique de Thiès (EPT), Sénégal.

**GitHub :** [https://github.com/lybass](https://github.com/lybass)

**Dépôt du projet :** [https://github.com/lybass/Projet_DE](https://github.com/lybass/Projet_DE)

---

## 📄 17. Licence et utilisation

Projet à vocation pédagogique et de démonstration.

Les données utilisées sont simulées et ne représentent pas les données réelles de clients ou d'entreprises.

Vérifier les conditions de licence et de réutilisation des ressources du dépôt avant toute redistribution.

---

⭐ **Si ce projet vous intéresse, n'hésitez pas à explorer le dépôt et à suivre son évolution !**
