import pandas as pd

from src.analytics.aggregator import DataAggregator


def sample_data():
    return pd.DataFrame({
        "customer_id": ["C001", "C002", "C003"],
        "name": ["Arun", "Priya", "Karthik"],
        "age": [25, 30, 35],
        "city": ["Chennai", "Chennai", "Coimbatore"],
        "annual_revenue": [100000, 150000, 200000]
    })


def test_customer_summary():
    aggregator = DataAggregator()
    result = aggregator.get_customer_summary(sample_data())

    assert result["total_customers"] == 3
    assert result["average_age"] == 30
    assert result["total_revenue"] == 450000
    assert result["average_revenue"] == 150000


def test_city_summary():
    aggregator = DataAggregator()
    result = aggregator.get_city_summary(sample_data())

    assert len(result) == 2

    chennai = result[result["city"] == "Chennai"].iloc[0]

    assert chennai["customer_count"] == 2
    assert chennai["total_revenue"] == 250000
    assert chennai["average_revenue"] == 125000