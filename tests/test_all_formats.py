from src.ingestion.data_loader import DataLoader


def test_csv_format():
    loader = DataLoader()
    data = loader.load_data("data/raw/customers.csv")
    assert len(data) == 10


def test_excel_format():
    loader = DataLoader()
    data = loader.load_data("data/raw/employees.xlsx")
    assert len(data) == 4


def test_json_format():
    loader = DataLoader()
    data = loader.load_data("data/raw/support_tickets.json")
    assert len(data) == 3