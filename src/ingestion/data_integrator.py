import logging
import pandas as pd

logger = logging.getLogger(__name__)


class DataIntegrator:
    """Combines customer datasets using DataFrame joins."""

    def merge_customers(self, customers, enriched_customers):
        if "customer_id" not in customers.columns:
            raise ValueError("customers must contain customer_id")

        if "customer_id" not in enriched_customers.columns:
            raise ValueError(
                "enriched_customers must contain customer_id"
            )

        merged_data = customers.merge(
            enriched_customers,
            on="customer_id",
            how="left",
            suffixes=("", "_external")
        )

        logger.info("Customer datasets merged successfully")
        return merged_data