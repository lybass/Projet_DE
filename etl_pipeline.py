import pandas as pd
import numpy as np
import os
from datetime import datetime
from minio_client import upload_all_to_minio

# Fichiers sources
CRM_FILE = "crm.csv"
PUBS_FILE = "publicites.csv"
LOGS_FILE = "logs_web.csv"

# Répertoire de sortie
OUTPUT_DIR = "data"

# Catégorisation des interactions CRM
INTERACTION_CATEGORIES = {
    "Premier contact": "Acquisition",
    "Prospect": "Acquisition",
    "Ajout au panier": "Conversion",
    "Commande validée": "Conversion",
    "Achat terminé": "Conversion",
    "Client fidèle": "Fidélisation",
    "Relance commerciale": "Relance",
    "Réclamation": "Support"
}

# Catégorisation des pages visitées
PAGE_CATEGORIES = {
    "accueil": "Accueil",
    "promotions": "Promotions",
    "categories/electronique": "Catégorie",
    "categories/mode": "Catégorie",
    "categories/alimentation": "Catégorie",
    "produit/samsung-galaxy-a56": "Produit",
    "produit/iphone-15": "Produit",
    "produit/tecno-spark-30": "Produit",
    "produit/infinix-note-50": "Produit",
    "panier": "Panier",
    "commande": "Commande",
    "paiement": "Paiement",
    "contact": "Contact",
    "blog": "Blog"
}


def extract() -> tuple:
    """Charge les 3 fichiers CSV dans des DataFrames."""
    print("  → Extraction des données...")

    crm = pd.read_csv(CRM_FILE)
    pubs = pd.read_csv(PUBS_FILE)
    logs = pd.read_csv(LOGS_FILE)

    print(f"CRM : {len(crm)} clients")
    print(f"Publicités : {len(pubs)} campagnes")
    print(f"Logs Web : {len(logs)} sessions")

    return crm, pubs, logs


def clean_crm(crm: pd.DataFrame) -> pd.DataFrame:
    """Nettoie et enrichit les données CRM."""
    print(" Nettoyage CRM...")

    df = crm.copy()

    # 1. Suppression des doublons
    avant = len(df)
    df = df.drop_duplicates(subset="client_id")
    if len(df) < avant:
        print(f"{avant - len(df)} doublons supprimés")

    # 2. Standardisation des emails (minuscules)
    df["email"] = df["email"].str.lower().str.strip()

    # 3. Nettoyage des téléphones (garder uniquement chiffres et +)
    df["telephone"] = df["telephone"].astype(str).str.replace(r"\s+", "", regex=True)

    # 4. Standardisation des villes (capitalize)
    df["ville"] = df["ville"].str.strip().str.title()

    # 5. Catégorisation des interactions
    df["categorie_interaction"] = df["historique_interactions"].map(INTERACTION_CATEGORIES)
    df["est_client_fidele"] = (df["historique_interactions"] == "Client fidèle").astype(int)
    df["a_achète"] = df["historique_interactions"].isin([
        "Commande validée", "Achat terminé", "Client fidèle"
    ]).astype(int)

    return df


def clean_publicites(pubs: pd.DataFrame) -> pd.DataFrame:
    """Nettoie et enrichit les données publicitaires."""
    print("  Nettoyage publicités...")

    df = pubs.copy()

    # 1. Conversion de la date
    df["date_diffusion"] = pd.to_datetime(df["date_diffusion"], errors="coerce")

    # 2. Suppression des lignes avec dates invalides
    avant = len(df)
    df = df.dropna(subset=["date_diffusion"])
    if len(df) < avant:
        print(f"{avant - len(df)} lignes avec dates invalides supprimées")

    # 3. Cohérence des métriques
    incohérences = df[(df["clics"] > df["impressions"]) | (df["conversions"] > df["clics"])]
    if len(incohérences) > 0:
        # Forcer la cohérence : conversions <= clics <= impressions
        df["clics"] = df[["clics", "impressions"]].min(axis=1)
        df["conversions"] = df[["conversions", "clics"]].min(axis=1)
        print(f"    {len(incohérences)} lignes avec métriques incohérentes corrigées")

    # 4. Calculs dérivés
    df["taux_clics_ctr"] = np.where(df["impressions"] > 0, df["clics"] / df["impressions"] * 100, 0)
    df["taux_conversion"] = np.where(df["clics"] > 0, df["conversions"] / df["clics"] * 100, 0)
    df["cout_par_clic_cpc"] = np.where(df["clics"] > 0, df["budget_fcfa"] / df["clics"], 0)
    df["cout_par_acquisition_cpa"] = np.where(df["conversions"] > 0, df["budget_fcfa"] / df["conversions"], 0)

    return df


def clean_logs(logs: pd.DataFrame) -> pd.DataFrame:
    """Nettoie et enrichit les données de logs web."""
    print("  Nettoyage logs web...")

    df = logs.copy()

    # 1. Conversion de la date
    df["date_heure_visite"] = pd.to_datetime(df["date_heure_visite"], errors="coerce")

    # 2. Suppression des dates invalides
    avant = len(df)
    df = df.dropna(subset=["date_heure_visite"])
    if len(df) < avant:
        print(f"{avant - len(df)} logs avec dates invalides supprimés")

    # 3. Filtrage des durées aberrantes (< 1s ou > 1h)
    avant = len(df)
    df = df[(df["duree_visite_secondes"] >= 1) & (df["duree_visite_secondes"] <= 3600)]
    if len(df) < avant:
        print(f"{avant - len(df)} logs avec durées aberrantes supprimés")

    # 4. Extraction de la date (jour) et heure
    df["date_visite"] = df["date_heure_visite"].dt.date
    df["heure_visite"] = df["date_heure_visite"].dt.hour

    # 5. Catégorisation des pages
    def categoriser_page(url):
        for key, cat in PAGE_CATEGORIES.items():
            if key in url:
                return cat
        return "Autre"

    df["categorie_page"] = df["page_visitee"].apply(categoriser_page)

    # 6. Session courte (< 30s = rebond potentiel)
    df["est_rebond"] = (df["duree_visite_secondes"] < 30).astype(int)

    # 7. Tranche horaire
    def tranche_horaire(h):
        if 6 <= h < 12:
            return "Matin"
        elif 12 <= h < 18:
            return "Après-midi"
        elif 18 <= h < 22:
            return "Soirée"
        else:
            return "Nuit"

    df["tranche_horaire"] = df["heure_visite"].apply(tranche_horaire)

    return df


def join_data(crm: pd.DataFrame, pubs: pd.DataFrame, logs: pd.DataFrame) -> pd.DataFrame:
    """Fusionne les 3 DataFrames en un seul."""
    print("Jointure des données...")

    # Logs + CRM (left join pour garder tous les logs)
    merged = logs.merge(crm, on="client_id", how="left", suffixes=("", "_client"))

    # Renommer les colonnes CRM pour éviter les confusions
    merged = merged.rename(columns={
        "ville": "ville_visite",
        "ville_client": "ville_client",
        "nom": "nom_client",
        "prenom": "prenom_client"
    })

    # Logs + Publicités
    merged = merged.merge(pubs, on="campagne_id", how="left", suffixes=("", "_pub"))

    # Renommer les colonnes pubs
    merged = merged.rename(columns={
        "nom_campagne": "nom_campagne",
        "date_diffusion": "date_diffusion_campagne",
        "plateforme": "plateforme_pub"
    })

    print(f"DataFrame fusionné : {len(merged)} lignes, {len(merged.columns)} colonnes")

    return merged


def calculate_kpis(merged: pd.DataFrame, pubs_cleaned: pd.DataFrame) -> dict:
    """Calcule tous les KPIs agrégés."""
    print("Calcul des KPIs...")

    kpis = {}

    # --- KPIs par campagne ---
    kpi_campagnes = pubs_cleaned.copy()
    # Ajouter les métriques depuis les logs
    stats_logs = merged.groupby("campagne_id").agg(
        visites_totales=("session_id", "count"),
        visites_uniques=("client_id", "nunique"),
        duree_moyenne_visite=("duree_visite_secondes", "mean"),
        taux_rebond=("est_rebond", "mean"),
    ).reset_index()

    kpi_campagnes = kpi_campagnes.merge(stats_logs, on="campagne_id", how="left")
    kpi_campagnes["taux_rebond"] = (kpi_campagnes["taux_rebond"] * 100).round(2)
    kpi_campagnes["visites_par_client"] = (
        kpi_campagnes["visites_totales"] / kpi_campagnes["visites_uniques"].replace(0, np.nan)
    ).round(2)

    # ROI estimé (valeur moyenne = 25000 FCFA par conversion)
    VALEUR_MOYENNE_CONVERSION = 25000
    kpi_campagnes["roi_estime"] = np.where(
        kpi_campagnes["budget_fcfa"] > 0,
        ((kpi_campagnes["conversions"] * VALEUR_MOYENNE_CONVERSION - kpi_campagnes["budget_fcfa"])
         / kpi_campagnes["budget_fcfa"] * 100),
        0
    ).round(2)

    # Arrondir les métriques dérivées
    kpi_campagnes["taux_clics_ctr"] = kpi_campagnes["taux_clics_ctr"].round(2)
    kpi_campagnes["taux_conversion"] = kpi_campagnes["taux_conversion"].round(2)
    kpi_campagnes["cout_par_clic_cpc"] = kpi_campagnes["cout_par_clic_cpc"].round(2)
    kpi_campagnes["cout_par_acquisition_cpa"] = kpi_campagnes["cout_par_acquisition_cpa"].round(2)

    kpis["campagnes"] = kpi_campagnes

    # --- KPIs par source de trafic ---
    kpi_sources = merged.groupby("source_trafic").agg(
        visites=("session_id", "count"),
        visiteurs_uniques=("client_id", "nunique"),
        duree_moyenne=("duree_visite_secondes", "mean"),
        taux_rebond=("est_rebond", "mean"),
        pages_categorie_produit=("categorie_page", lambda x: (x == "Produit").sum()),
        pages_panier_commande=("categorie_page", lambda x: (x.isin(["Panier", "Commande", "Paiement"])).sum()),
    ).reset_index()

    kpi_sources["taux_rebond"] = (kpi_sources["taux_rebond"] * 100).round(2)
    kpi_sources["duree_moyenne"] = kpi_sources["duree_moyenne"].round(0).astype(int)
    kpi_sources["taux_conversion_estime"] = (
        kpi_sources["pages_panier_commande"] / kpi_sources["visites"] * 100
    ).round(2)

    kpis["sources"] = kpi_sources

    # --- KPIs par plateforme publicitaire ---
    kpi_plateformes = pubs_cleaned.groupby("plateforme").agg(
        campagnes=("campagne_id", "count"),
        budget_total=("budget_fcfa", "sum"),
        impressions_total=("impressions", "sum"),
        clics_total=("clics", "sum"),
        conversions_total=("conversions", "sum"),
        ctr_moyen=("taux_clics_ctr", "mean"),
        taux_conversion_moyen=("taux_conversion", "mean"),
        cpc_moyen=("cout_par_clic_cpc", "mean"),
        cpa_moyen=("cout_par_acquisition_cpa", "mean"),
    ).reset_index()

    kpi_plateformes["ctr_moyen"] = kpi_plateformes["ctr_moyen"].round(2)
    kpi_plateformes["taux_conversion_moyen"] = kpi_plateformes["taux_conversion_moyen"].round(2)
    kpi_plateformes["cpc_moyen"] = kpi_plateformes["cpc_moyen"].round(2)
    kpi_plateformes["cpa_moyen"] = kpi_plateformes["cpa_moyen"].round(2)

    kpis["plateformes"] = kpi_plateformes

    # --- KPIs par catégorie de page ---
    kpi_pages = merged.groupby("categorie_page").agg(
        visites=("session_id", "count"),
        visiteurs_uniques=("client_id", "nunique"),
        duree_moyenne=("duree_visite_secondes", "mean"),
        taux_rebond=("est_rebond", "mean"),
    ).reset_index()

    kpi_pages["taux_rebond"] = (kpi_pages["taux_rebond"] * 100).round(2)
    kpi_pages["duree_moyenne"] = kpi_pages["duree_moyenne"].round(0).astype(int)
    kpi_pages["pourcentage_visites"] = (kpi_pages["visites"] / kpi_pages["visites"].sum() * 100).round(2)

    kpis["pages"] = kpi_pages

    # --- KPIs par ville ---
    kpi_villes = merged.groupby("ville_visite").agg(
        visites=("session_id", "count"),
        visiteurs_uniques=("client_id", "nunique"),
        duree_moyenne=("duree_visite_secondes", "mean"),
    ).reset_index()

    kpi_villes["duree_moyenne"] = kpi_villes["duree_moyenne"].round(0).astype(int)
    kpi_villes = kpi_villes.sort_values("visites", ascending=False)

    kpis["villes"] = kpi_villes

    return kpis


def export_results(merged: pd.DataFrame, kpis: dict):
    """Exporte les résultats dans le dossier data/."""
    print("Export des résultats...")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Données fusionnées et nettoyées
    merged_path = os.path.join(OUTPUT_DIR, "donnees_fusionnees.csv")
    merged.to_csv(merged_path, index=False, encoding="utf-8")
    print(f"{merged_path}")

    # 2. KPIs par campagne
    path = os.path.join(OUTPUT_DIR, "kpis_campagnes.csv")
    kpis["campagnes"].to_csv(path, index=False, encoding="utf-8")
    print(f"{path}")

    # 3. KPIs par source de trafic
    path = os.path.join(OUTPUT_DIR, "kpis_sources.csv")
    kpis["sources"].to_csv(path, index=False, encoding="utf-8")
    print(f"{path}")

    # 4. KPIs par plateforme publicitaire
    path = os.path.join(OUTPUT_DIR, "kpis_plateformes.csv")
    kpis["plateformes"].to_csv(path, index=False, encoding="utf-8")
    print(f"{path}")

    # 5. KPIs par catégorie de page
    path = os.path.join(OUTPUT_DIR, "kpis_pages.csv")
    kpis["pages"].to_csv(path, index=False, encoding="utf-8")
    print(f"{path}")

    # 6. KPIs par ville
    path = os.path.join(OUTPUT_DIR, "kpis_villes.csv")
    kpis["villes"].to_csv(path, index=False, encoding="utf-8")
    print(f"{path}")


def run_etl(upload_to_minio=True):
    """Exécute le pipeline ETL complet.

    Args:
        upload_to_minio: Si True, upload les données vers MinIO
    """
    print("PIPELINE ETL - CAMPAGNES MARKETING")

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

    # 5. Export local
    export_results(merged, kpis)

    # 6. Upload vers MinIO (architecture Medallion)
    if upload_to_minio:
        try:
            upload_all_to_minio(
                crm_clean=crm_clean,
                pubs_clean=pubs_clean,
                logs_clean=logs_clean,
                merged_df=merged,
                kpis=kpis
            )
        except Exception as e:
            print(f"\nAttention : Impossible d'uploader vers MinIO ({e})")
            print("Les données sont sauvegardées localement dans data/")

    print("  Pipeline ETL terminé avec succès !")

    # Résumé rapide
    print(f"\n  Résumé des KPIs :")
    print(f"{len(kpis['campagnes'])} campagnes analysées")
    print(f"{len(kpis['sources'])} sources de trafic")
    print(f"{len(kpis['plateformes'])} plateformes publicitaires")
    print(f"{len(kpis['pages'])} catégories de pages")
    print(f"{len(kpis['villes'])} villes visitées")
    print()

    return merged, kpis


if __name__ == "__main__":
    run_etl()