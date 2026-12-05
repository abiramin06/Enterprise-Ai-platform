import pandas as pd
import pytest

from src.ingestion.data_integrator import DataIntegrator


def test_merge_customers():
    customers = pd.DataFrame({
        "customer_id": ["C001", "C002"],
        "name": ["Arun", "Priya"]
    })

    enriched = pd.DataFrame({
        "customer_id": ["C001", "C002"],
        "external_email": [
            "arun@example.com",
            "priya@example.com"
        ]
    })

    integrator = DataIntegrator()
    result = integrator.merge_customers(customers, enriched)

    assert len(result) == 2
    assert "external_email" in result.columns
    assert result.loc[0, "external_email"] == "arun@example.com"


def test_left_join_preserves_customers():
    customers = pd.DataFrame({
        "customer_id": ["C001", "C002", "C003"],
        "name": ["Arun", "Priya", "Karthik"]
    })

    enriched = pd.DataFrame({
        "customer_id": ["C001", "C002"],
        "external_email": [
            "arun@example.com",
            "priya@example.com"
        ]
    })

    integrator = DataIntegrator()
    result = integrator.merge_customers(customers, enriched)

    assert len(result) == 3
    assert pd.isna(result.loc[2, "external_email"])


def test_missing_customer_id_raises_error():
    customers = pd.DataFrame({"name": ["Arun"]})
    enriched = pd.DataFrame({
        "customer_id": ["C001"],
        "external_email": ["arun@example.com"]
    })

    integrator = DataIntegrator()

    with pytest.raises(ValueError):
        integrator.merge_customers(customers, enriched)