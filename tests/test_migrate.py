from datetime import datetime
from pathlib import Path
import importlib.util

import numpy as np
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
MIGRATE_PATH = ROOT_DIR / "scripts" / "migrate.py"

spec = importlib.util.spec_from_file_location("migrate", MIGRATE_PATH)
migrate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migrate)


def test_clean_column_names():
    df = pd.DataFrame(
        columns=[
            " Name ",
            "Medical Condition",
            "Date of Admission",
            "Blood Type",
        ]
    )

    result = migrate.clean_column_names(df)

    assert list(result.columns) == [
        "name",
        "medical_condition",
        "date_of_admission",
        "blood_type",
    ]


def test_clean_data_removes_duplicates_and_formats_values():
    df = pd.DataFrame(
        [
            {
                "Name": "Alice",
                "Age": 30,
                "Gender": "Female",
                "Blood Type": "A+",
                "Medical Condition": "Cancer",
                "Date of Admission": "2024-01-01",
                "Doctor": "Dr Smith",
                "Hospital": "Paris Hospital",
                "Insurance Provider": "Provider A",
                "Billing Amount": 1200.50,
                "Room Number": 101,
                "Admission Type": "Emergency",
                "Discharge Date": "2024-01-05",
                "Medication": "Aspirin",
                "Test Results": "Normal",
            },
            {
                "Name": "Alice",
                "Age": 30,
                "Gender": "Female",
                "Blood Type": "A+",
                "Medical Condition": "Cancer",
                "Date of Admission": "2024-01-01",
                "Doctor": "Dr Smith",
                "Hospital": "Paris Hospital",
                "Insurance Provider": "Provider A",
                "Billing Amount": 1200.50,
                "Room Number": 101,
                "Admission Type": "Emergency",
                "Discharge Date": "2024-01-05",
                "Medication": "Aspirin",
                "Test Results": "Normal",
            },
        ]
    )

    result = migrate.clean_data(df)

    assert len(result) == 1
    assert result.duplicated().sum() == 0
    assert "medical_condition" in result.columns
    assert pd.api.types.is_datetime64_any_dtype(result["date_of_admission"])
    assert pd.api.types.is_datetime64_any_dtype(result["discharge_date"])
    assert result.iloc[0]["room_number"] == "101"


def test_dataframe_to_documents():
    df = pd.DataFrame(
        [
            {
                "name": "Alice",
                "age": np.int64(30),
                "medical_condition": "Cancer",
                "billing_amount": np.float64(1200.50),
                "date_of_admission": pd.Timestamp("2024-01-01"),
                "test_results": None,
            }
        ]
    )

    documents = migrate.dataframe_to_documents(df)

    assert isinstance(documents, list)
    assert len(documents) == 1
    assert documents[0]["name"] == "Alice"
    assert documents[0]["age"] == 30
    assert isinstance(documents[0]["age"], int)
    assert documents[0]["billing_amount"] == 1200.50
    assert isinstance(documents[0]["billing_amount"], float)
    assert isinstance(documents[0]["date_of_admission"], datetime)
    assert documents[0]["test_results"] is None


def test_convert_value_for_mongo():
    assert migrate.convert_value_for_mongo(np.int64(10)) == 10
    assert isinstance(migrate.convert_value_for_mongo(np.int64(10)), int)

    assert migrate.convert_value_for_mongo(np.float64(10.5)) == 10.5
    assert isinstance(migrate.convert_value_for_mongo(np.float64(10.5)), float)

    converted_date = migrate.convert_value_for_mongo(pd.Timestamp("2024-01-01"))
    assert isinstance(converted_date, datetime)

    assert migrate.convert_value_for_mongo(np.nan) is None