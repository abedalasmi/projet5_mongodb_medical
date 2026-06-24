import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from pymongo import MongoClient


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "healthcare_dataset.csv"
CLEAN_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "healthcare_dataset_clean.csv"

DATABASE_NAME = "medical_db"
COLLECTION_NAME = "patients"

EXPECTED_COLUMNS = {
    "name",
    "age",
    "gender",
    "blood_type",
    "medical_condition",
    "date_of_admission",
    "doctor",
    "hospital",
    "insurance_provider",
    "billing_amount",
    "room_number",
    "admission_type",
    "discharge_date",
    "medication",
    "test_results",
}


def check_file_exists(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")


def load_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def check_expected_columns(df: pd.DataFrame) -> None:
    existing_columns = set(df.columns)
    missing_columns = EXPECTED_COLUMNS - existing_columns

    if missing_columns:
        raise ValueError(f"Colonnes manquantes : {sorted(missing_columns)}")

    print("Colonnes attendues : OK")


def check_duplicates(df: pd.DataFrame) -> None:
    duplicate_count = int(df.duplicated().sum())

    if duplicate_count != 0:
        raise ValueError(f"Doublons détectés dans le fichier nettoyé : {duplicate_count}")

    print("Doublons dans le fichier nettoyé : OK")


def display_missing_values(df: pd.DataFrame) -> None:
    print("\nValeurs manquantes par colonne :")
    print(df.isna().sum())


def display_data_types(df: pd.DataFrame) -> None:
    print("\nTypes des colonnes :")
    print(df.dtypes)


def get_mongodb_collection():
    load_dotenv(PROJECT_ROOT / ".env")

    mongo_uri = os.getenv("MONGO_URI")

    if not mongo_uri:
        raise ValueError("La variable MONGO_URI est absente du fichier .env")

    client = MongoClient(mongo_uri)
    database = client[DATABASE_NAME]
    collection = database[COLLECTION_NAME]

    return client, collection


def check_mongodb_count(expected_count: int) -> None:
    client, collection = get_mongodb_collection()

    try:
        mongo_count = collection.count_documents({})
    finally:
        client.close()

    print(f"\nNombre de lignes dans le CSV nettoyé : {expected_count}")
    print(f"Nombre de documents dans MongoDB : {mongo_count}")

    if mongo_count != expected_count:
        raise ValueError(
            f"Incohérence détectée : CSV nettoyé = {expected_count}, MongoDB = {mongo_count}"
        )

    print("Cohérence CSV nettoyé / MongoDB : OK")


def main() -> None:
    print("Contrôle d'intégrité des données")
    print("--------------------------------")

    check_file_exists(RAW_DATA_PATH)
    check_file_exists(CLEAN_DATA_PATH)

    raw_df = load_csv(RAW_DATA_PATH)
    clean_df = load_csv(CLEAN_DATA_PATH)

    removed_duplicates = len(raw_df) - len(clean_df)

    print(f"Nombre de lignes dans le CSV brut : {len(raw_df)}")
    print(f"Nombre de lignes dans le CSV nettoyé : {len(clean_df)}")
    print(f"Doublons supprimés : {removed_duplicates}")

    check_expected_columns(clean_df)
    check_duplicates(clean_df)
    display_missing_values(clean_df)
    display_data_types(clean_df)
    check_mongodb_count(len(clean_df))

    print("\nContrôle d'intégrité terminé avec succès.")


if __name__ == "__main__":
    main()