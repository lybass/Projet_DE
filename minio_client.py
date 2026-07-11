"""
Module de connexion et d'interaction avec MinIO.
Architecture Medallion : Bronze → Silver → Gold
"""

import os
import io
import pandas as pd
from minio import Minio
from minio.error import S3Error

# Configuration MinIO
MINIO_ENDPOINT = "localhost:9000"
MINIO_ACCESS_KEY = "admin"
MINIO_SECRET_KEY = "password"
MINIO_BUCKET_BRONZE = "bronze"
MINIO_BUCKET_SILVER = "silver"
MINIO_BUCKET_GOLD = "gold"
MINIO_SECURE = False  # False car on est en local (HTTP)

# Chemin local pour les fichiers CSV
LOCAL_BRONZE = "."
LOCAL_SILVER = "data"
LOCAL_GOLD = "data"


def connecter_minio() -> Minio:
    """Établit la connexion au serveur MinIO."""
    client = Minio(
        MINIO_ENDPOINT,
        access_key=MINIO_ACCESS_KEY,
        secret_key=MINIO_SECRET_KEY,
        secure=MINIO_SECURE
    )
    return client


def initialiser_buckets(client: Minio):
    """Crée les 3 buckets (bronze, silver, gold) s'ils n'existent pas encore."""
    buckets = [MINIO_BUCKET_BRONZE, MINIO_BUCKET_SILVER, MINIO_BUCKET_GOLD]
    for bucket in buckets:
        if not client.bucket_exists(bucket):
            client.make_bucket(bucket)
            print(f"Bucket '{bucket}' créé")
        else:
            print(f"Bucket '{bucket}' existe déjà")


def upload_fichier(client: Minio, bucket: str, chemin_local: str, nom_fichier: str):
    """
    Upload un fichier CSV vers MinIO.

    Args:
        client: Client MinIO connecté
        bucket: Nom du bucket (bronze/silver/gold)
        chemin_local: Chemin du fichier en local
        nom_fichier: Nom du fichier (ex: "crm.csv")
    """
    chemin_complet = os.path.join(chemin_local, nom_fichier)
    if not os.path.exists(chemin_complet):
        print(f"Fichier introuvable : {chemin_complet}")
        return

    try:
        result = client.fput_object(
            bucket,
            nom_fichier,
            chemin_complet,
            content_type="text/csv"
        )
        print(f"{bucket}/{nom_fichier} uploadé (ETag: {result.etag[:8]}...)")
    except S3Error as e:
        print(f"Erreur upload {nom_fichier} : {e}")


def upload_dataframe(client: Minio, bucket: str, df: pd.DataFrame, nom_fichier: str):
    """
    Upload un DataFrame pandas directement vers MinIO (sans fichier temporaire).

    Args:
        client: Client MinIO connecté
        bucket: Nom du bucket (bronze/silver/gold)
        df: DataFrame pandas à uploader
        nom_fichier: Nom du fichier (ex: "crm_clean.csv")
    """
    try:
        # Convertir le DataFrame en CSV en mémoire
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False, encoding="utf-8")
        csv_bytes = csv_buffer.getvalue().encode("utf-8")

        # Upload depuis le buffer mémoire
        result = client.put_object(
            bucket,
            nom_fichier,
            io.BytesIO(csv_bytes),
            length=len(csv_bytes),
            content_type="text/csv"
        )
        print(f"{bucket}/{nom_fichier} uploadé ({len(df)} lignes)")
    except S3Error as e:
        print(f"Erreur upload {nom_fichier} : {e}")


def telecharger_fichier(client: Minio, bucket: str, nom_fichier: str, destination: str):
    """
    Télécharge un fichier depuis MinIO.

    Args:
        client: Client MinIO connecté
        bucket: Nom du bucket
        nom_fichier: Nom du fichier dans MinIO
        destination: Chemin de destination local
    """
    try:
        client.fget_object(bucket, nom_fichier, destination)
        print(f"{bucket}/{nom_fichier} téléchargé vers {destination}")
    except S3Error as e:
        print(f"Erreur téléchargement {nom_fichier} : {e}")


def upload_bronze(client: Minio):
    """Upload les fichiers CSV bruts vers le bucket bronze."""
    print("\nBronze (données brutes)")
    fichiers = ["crm.csv", "publicites.csv", "logs_web.csv"]
    for fichier in fichiers:
        upload_fichier(client, MINIO_BUCKET_BRONZE, LOCAL_BRONZE, fichier)


def upload_silver(client: Minio, crm_clean, pubs_clean, logs_clean):
    """Upload les DataFrames nettoyés vers le bucket silver."""
    print("\nSilver (données nettoyées)")
    upload_dataframe(client, MINIO_BUCKET_SILVER, crm_clean, "crm_clean.csv")
    upload_dataframe(client, MINIO_BUCKET_SILVER, pubs_clean, "publicites_clean.csv")
    upload_dataframe(client, MINIO_BUCKET_SILVER, logs_clean, "logs_web_clean.csv")


def upload_gold(client: Minio, merged_df, kpis):
    """Upload les données fusionnées et les KPIs vers le bucket gold."""
    print("\nGold (données métier)")
    upload_dataframe(client, MINIO_BUCKET_GOLD, merged_df, "donnees_fusionnees.csv")
    upload_dataframe(client, MINIO_BUCKET_GOLD, kpis["campagnes"], "kpis_campagnes.csv")
    upload_dataframe(client, MINIO_BUCKET_GOLD, kpis["sources"], "kpis_sources.csv")
    upload_dataframe(client, MINIO_BUCKET_GOLD, kpis["plateformes"], "kpis_plateformes.csv")
    upload_dataframe(client, MINIO_BUCKET_GOLD, kpis["pages"], "kpis_pages.csv")
    upload_dataframe(client, MINIO_BUCKET_GOLD, kpis["villes"], "kpis_villes.csv")


def upload_all_to_minio(crm_clean=None, pubs_clean=None, logs_clean=None, merged_df=None, kpis=None):
    """
    Fonction principale : upload toutes les données vers MinIO.
    Appelle les fonctions bronze, silver et gold.

    Args:
        crm_clean, pubs_clean, logs_clean: DataFrames nettoyés (pour silver)
        merged_df: DataFrame fusionné (pour gold)
        kpis: Dictionnaire des KPIs (pour gold)
    """
    print("  UPLOAD VERS MINIO (Medallion)")

    try:
        client = connecter_minio()
        initialiser_buckets(client)

        # Bronze : toujours uploader les fichiers bruts
        upload_bronze(client)

        # Silver : uploader les DataFrames nettoyés si fournis
        if crm_clean is not None and pubs_clean is not None and logs_clean is not None:
            upload_silver(client, crm_clean, pubs_clean, logs_clean)

        # Gold : uploader les données fusionnées et KPIs si fournis
        if merged_df is not None and kpis is not None:
            upload_gold(client, merged_df, kpis)

        print("\nUpload vers MinIO terminé avec succès !")
        print("  Console MinIO : http://localhost:9001")
        print("  Identifiants  : admin / Admin123!")

    except S3Error as e:
        print(f"\nErreur de connexion à MinIO : {e}")
        print("Vérifiez que MinIO est lancé : docker compose up -d")


if __name__ == "__main__":
    # Test de connexion
    upload_all_to_minio()