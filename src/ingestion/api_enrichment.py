import requests
import logging


logger = logging.getLogger(__name__)


class APIEnricher:
    """
    Fetches external information using REST APIs.
    """

    def __init__(self, timeout=10):
        self.timeout = timeout

    def fetch_data(self, endpoint: str) -> list:

        try:
            response = requests.get(
                endpoint,
                timeout=self.timeout
            )

            response.raise_for_status()

            data = response.json()

            logger.info("External API data fetched successfully")

            return data

        except requests.exceptions.Timeout:
            logger.error("API request timed out")
            raise

        except requests.exceptions.HTTPError:
            logger.error("API returned an unsuccessful HTTP status")
            raise

        except requests.exceptions.RequestException:
            logger.exception("API connection failed")
            raise

    def enrich_customers(self, customers):

        external_data = self.fetch_data(
            "https://jsonplaceholder.typicode.com/users"
        )

        external_lookup = {
            item["id"]: item
            for item in external_data
        }

        enriched_customers = customers.copy()

        enriched_customers["external_email"] = (
            enriched_customers["customer_id"]
            .str.extract(r"(\d+)$")[0]
            .astype(int)
            .map(lambda customer_id: external_lookup.get(
                customer_id, {}
            ).get("email"))
        )

        return enriched_customers