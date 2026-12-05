import pandas as pd

from src.ingestion.data_cleaner import DataCleaner


def test_duplicate_removal():

    data = pd.DataFrame({
        "customer_id": ["C001", "C001", "C002"],
        "age": [25, 25, 30]
    })

    cleaner = DataCleaner()
    result = cleaner.clean_data(data)

    assert len(result) == 2


def test_missing_value_handling():

    data = pd.DataFrame({
        "age": [25, None, 35],
        "city": ["Chennai", None, "Salem"]
    })

    cleaner = DataCleaner()
    result = cleaner.clean_data(data)

    assert result["age"].isnull().sum() == 0
    assert result["city"].isnull().sum() == 0


def test_original_data_unchanged():

    data = pd.DataFrame({
        "age": [25, None, 35]
    })

    cleaner = DataCleaner()
    cleaner.clean_data(data)

    assert data["age"].isnull().sum() == 1