import pandas as pd


class DataAggregator:
    """Performs customer data aggregation."""

    def get_customer_summary(self, data):
        return {
            "total_customers": len(data),
            "average_age": round(data["age"].mean(), 2),
            "total_revenue": round(
                data["annual_revenue"].sum(), 2
            ),
            "average_revenue": round(
                data["annual_revenue"].mean(), 2
            )
        }

    def get_city_summary(self, data):
        return (
            data.groupby("city")
            .agg(
                customer_count=("customer_id", "count"),
                total_revenue=("annual_revenue", "sum"),
                average_revenue=("annual_revenue", "mean")
            )
            .reset_index()
        )