from src.ingestion.data_loader import DataLoader


def test_csv_loading():

    loader = DataLoader()

    data = loader.load_data(
        "data/raw/customers.csv"
    )

    assert len(data) == 10
    assert "customer_id" in data.columns
    assert "annual_revenue" in data.columns


def test_data_summary():

    loader = DataLoader()

    data = loader.load_data(
        "data/raw/customers.csv"
    )

    summary = loader.get_data_summary(data)

    assert summary["total_rows"] == 10
    assert summary["total_columns"] == 5