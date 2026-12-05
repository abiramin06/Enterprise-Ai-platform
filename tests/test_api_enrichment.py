from unittest.mock import Mock, patch

import pytest
import requests

from src.ingestion.api_enrichment import APIEnricher


def test_api_success():

    enricher = APIEnricher()

    mock_response = Mock()
    mock_response.json.return_value = [
        {"id": 1, "email": "test@example.com"}
    ]

    with patch(
        "src.ingestion.api_enrichment.requests.get",
        return_value=mock_response
    ) as mock_get:

        result = enricher.fetch_data(
            "https://example.com/api"
        )

        assert len(result) == 1
        mock_response.raise_for_status.assert_called_once()
        mock_get.assert_called_once()


def test_api_timeout():

    enricher = APIEnricher()

    with patch(
        "src.ingestion.api_enrichment.requests.get",
        side_effect=requests.exceptions.Timeout
    ):

        with pytest.raises(requests.exceptions.Timeout):
            enricher.fetch_data("https://example.com/api")


def test_api_http_error():

    enricher = APIEnricher()

    mock_response = Mock()
    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Not Found")
    )

    with patch(
        "src.ingestion.api_enrichment.requests.get",
        return_value=mock_response
    ):

        with pytest.raises(requests.exceptions.HTTPError):
            enricher.fetch_data("https://example.com/api")