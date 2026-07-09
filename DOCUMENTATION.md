# Documentation du projet — Campagnes marketing (version simplifiée)

## Table des matières

1. Présentation
2. Architecture et fichiers
3. Génération des données
4. Pipeline ETL (résumé)
5. Fonctions ETL (résumé)
6. KPIs importants
7. Fichiers de sortie
8. Exécution
9. Stack technique
10. Améliorations possibles

---

## 1. Présentation

But du projet
- Simuler des données marketing pour une boutique e‑commerce (SenMarket).
- Nettoyer et fusionner les données (CRM, publicités, logs web).
- Calculer des KPIs pour mesurer l'efficacité des campagnes.

Sources de données
- CRM : informations clients
- Plateformes publicitaires : campagnes, impressions, clics, conversions
- Logs web : sessions, pages visitées, durée

---

## 2. Architecture et fichiers

Fichiers principaux
- `main.py` : point d'entrée
- `crm.py`, `publicite.py`, `logs_web.py` : scripts de génération
- `etl_pipeline.py` : pipeline ETL (extract, transform, load)
- CSV générés : `crm.csv`, `publicites.csv`, `logs_web.csv`
- Dossier de sortie : `data/` (fichiers de résultats)

---

## 3. Génération des données

`crm.py` (clients)
- Génère ~1000 clients.
- Colonnes principales : `client_id`, `nom`, `prenom`, `email`, `telephone`, `ville`, `historique_interactions`.

`publicite.py` (campagnes)
- Génère ~200 campagnes.
- Colonnes : `campagne_id`, `nom_campagne`, `date_diffusion`, `plateforme`, `budget_fcfa`, `impressions`, `clics`, `conversions`.

`logs_web.py` (sessions web)
- Génère ~10000 sessions.
- Colonnes : `session_id`, `date_heure_visite`, `page_visitee`, `duree_visite_secondes`, `utilisateur`, `client_id`, `campagne_id`, `ville`, `source_trafic`, `navigateur`, `appareil`.

---

## 4. Pipeline ETL (résumé)

Étapes principales
- Extract : lire `crm.csv`, `publicites.csv`, `logs_web.csv`.
- Transform : nettoyer chaque table (`clean_crm`, `clean_publicites`, `clean_logs`).
- Join : fusionner logs + CRM, puis ajouter les données de campagne (LEFT JOIN).
- KPIs : calculer indicateurs par campagne, source, plateforme, page, ville.
- Load : exporter les CSV résultants dans `data/`.

---

## 5. Fonctions ETL (résumé)

`extract()`
- Lit les trois CSV et retourne trois DataFrames pandas.

`clean_crm(crm)`
- Supprime doublons, normalise emails et téléphones, standardise les villes, crée des colonnes d'état (client fidèle, a_acheté...).

`clean_publicites(pubs)`
- Convertit les dates, corrige les métriques (conversions ≤ clics ≤ impressions), calcule CTR, taux de conversion, CPC, CPA.

`clean_logs(logs)`
- Convertit dates, filtre durées plausibles, crée `date_visite`, `heure_visite`, catégorise les pages, calcule `est_rebond` et `tranche_horaire`.

`join_data(crm, pubs, logs)`
- Enrichit les logs avec les données clients et campagnes (LEFT JOIN).

`calculate_kpis(merged, pubs_cleaned)`
- Calcule KPIs par campagne, source, plateforme, page et ville.

`export_results(merged, kpis)`
- Sauvegarde `donnees_fusionnees.csv` et les fichiers KPIs dans `data/`.

`run_etl()`
- Orchestration : extract → clean → join → calculate_kpis → export.

---

## 6. KPIs importants

- CTR = clics / impressions × 100
- Taux de conversion = conversions / clics × 100
- CPC = budget / clics
- CPA = budget / conversions
- ROI estimé = (revenu − budget) / budget × 100 (ex. revenu ≈ conversions × 25 000 FCFA)
- Taux de rebond = sessions < 30s / total × 100

Objectifs courants
- CTR > 5% ; Taux de conversion > 3% ; Taux de rebond < 40% ; ROI > 100% (idéal).

---

## 7. Fichiers de sortie

- `data/donnees_fusionnees.csv` : toutes les données fusionnées (une ligne par session).
- `data/kpis_campagnes.csv` : KPIs par campagne.
- `data/kpis_sources.csv` : KPIs par source de trafic.
- `data/kpis_plateformes.csv` : KPIs par plateforme publicitaire.
- `data/kpis_pages.csv` : KPIs par catégorie de page.
- `data/kpis_villes.csv` : KPIs par ville.

---

## 8. Exécution

Prérequis
- Python 3, bibliothèques `pandas`, `numpy`, `faker`.

Installation rapide

```bash
# Se placer dans le dossier du projet
cd Projet_DE

# Activer l'environnement virtuel (optionnel mais recommandé)
source venv/bin/activate

# Installer les dépendances
pip install pandas numpy faker
```

Lancer tout (génération + ETL)

```bash
python3 main.py
```

Lancer seulement l'ETL (si les CSV existent)

```bash
python3 etl_pipeline.py
```

