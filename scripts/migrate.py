import os
import numpy as np
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection


load_dotenv()


RAW_DATA_PATH = Path("data/raw/healthcare_dataset.csv")
PROCESSED_DATA_PATH = Path("data/processed/healthcare_dataset_clean.csv")

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = "medical_db"
COLLECTION_NAME = "patients"


def load_csv(file_path: Path) -> pd.DataFrame:
    """Charge le fichier CSV source dans un DataFrame pandas."""
    return pd.read_csv(file_path)


def display_dataset_info(df: pd.DataFrame, title: str) -> None:
    """Affiche les informations principales du dataset."""
    print(f"\n=== {title} ===")

    print("\nAperçu des données :")
    print(df.head())

    print("\nDimensions du dataset :")
    print(f"Lignes : {df.shape[0]}")
    print(f"Colonnes : {df.shape[1]}")

    print("\nColonnes disponibles :")
    for column in df.columns:
        print(f"- {column}")

    print("\nValeurs manquantes par colonne :")
    print(df.isna().sum())

    print("\nNombre de doublons :")
    print(df.duplicated().sum())


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Renomme les colonnes pour faciliter leur utilisation dans MongoDB."""
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie les données avant migration vers MongoDB."""
    df = df.copy()

    # Suppression des doublons
    df = df.drop_duplicates()

    # Nettoyage des noms de colonnes
    df = clean_column_names(df)

    # Conversion des colonnes de dates
    df["date_of_admission"] = pd.to_datetime(df["date_of_admission"], errors="coerce")
    df["discharge_date"] = pd.to_datetime(df["discharge_date"], errors="coerce")

    # Conversion du numéro de chambre en texte
    df["room_number"] = df["room_number"].astype(str)

    return df


def save_clean_data(df: pd.DataFrame, output_path: Path) -> None:
    """Sauvegarde les données nettoyées dans un fichier CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"\nFichier nettoyé sauvegardé ici : {output_path}")


def connect_to_mongodb() -> Collection:
    """Se connecte à MongoDB et retourne la collection patients."""
    if not MONGO_URI:
        raise ValueError("La variable MONGO_URI est absente du fichier .env")

    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    database = client[DATABASE_NAME]
    collection = database[COLLECTION_NAME]
    return collection


def convert_value_for_mongo(value):
    """Convertit les types pandas/numpy en types compatibles avec MongoDB."""
    if pd.isna(value):
        return None

    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()

    if isinstance(value, np.integer):
        return int(value)

    if isinstance(value, np.floating):
        return float(value)

    return value


def dataframe_to_documents(df: pd.DataFrame) -> list[dict]:
    """Transforme un DataFrame pandas en liste de documents MongoDB."""
    documents = []

    for record in df.to_dict(orient="records"):
        document = {
            key: convert_value_for_mongo(value)
            for key, value in record.items()
        }
        documents.append(document)

    return documents


def create_indexes(collection: Collection) -> None:
    """Crée des index pour améliorer les recherches fréquentes."""
    collection.create_index("name")
    collection.create_index("medical_condition")
    collection.create_index("date_of_admission")
    collection.create_index("hospital")
    print("Index créés avec succès.")


def insert_documents(collection: Collection, documents: list[dict]) -> None:
    """Insère les documents dans MongoDB."""
    # On vide la collection avant insertion pour éviter les doublons si le script est relancé.
    collection.delete_many({})

    if documents:
        result = collection.insert_many(documents)
        print(f"{len(result.inserted_ids)} documents insérés dans MongoDB.")
    else:
        print("Aucun document à insérer.")


def main() -> None:
    # 1. Chargement des données brutes
    raw_df = load_csv(RAW_DATA_PATH)
    display_dataset_info(raw_df, "Données brutes")

    # 2. Nettoyage des données
    clean_df = clean_data(raw_df)
    display_dataset_info(clean_df, "Données nettoyées")

    # 3. Sauvegarde locale du fichier nettoyé
    save_clean_data(clean_df, PROCESSED_DATA_PATH)

    # 4. Transformation en documents MongoDB
    documents = dataframe_to_documents(clean_df)

    # 5. Connexion à MongoDB
    collection = connect_to_mongodb()

    # 6. Insertion dans MongoDB
    insert_documents(collection, documents)

    # 7. Création des index
    create_indexes(collection)

    # 8. Vérification finale
    total_documents = collection.count_documents({})
    print(f"Nombre total de documents dans MongoDB : {total_documents}")


if __name__ == "__main__":
    main()