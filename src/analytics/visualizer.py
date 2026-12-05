import os
import matplotlib.pyplot as plt
import pandas as pd


class DataVisualizer:
    """Creates exploratory data analysis charts."""

    def __init__(self, output_dir="reports/charts"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def plot_customers_by_city(self, data):
        city_counts = data["city"].value_counts()

        plt.figure(figsize=(8, 5))
        city_counts.plot(kind="bar")
        plt.title("Customer Distribution by City")
        plt.xlabel("City")
        plt.ylabel("Number of Customers")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(
            self.output_dir, "customers_by_city.png"
        ))
        plt.close()

    def plot_age_distribution(self, data):
        plt.figure(figsize=(8, 5))
        plt.hist(data["age"], bins=10, edgecolor="black")
        plt.title("Customer Age Distribution")
        plt.xlabel("Age")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(
            self.output_dir, "age_distribution.png"
        ))
        plt.close()

    def plot_revenue_distribution(self, data):
        plt.figure(figsize=(8, 5))
        plt.hist(
            data["annual_revenue"],
            bins=10,
            edgecolor="black"
        )
        plt.title("Annual Revenue Distribution")
        plt.xlabel("Annual Revenue")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(
            self.output_dir, "revenue_distribution.png"
        ))
        plt.close()

    def plot_revenue_by_city(self, data):
        city_revenue = data.groupby("city")[
            "annual_revenue"
        ].sum()

        plt.figure(figsize=(8, 5))
        city_revenue.plot(kind="bar")
        plt.title("Total Revenue by City")
        plt.xlabel("City")
        plt.ylabel("Total Annual Revenue")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(
            self.output_dir, "revenue_by_city.png"
        ))
        plt.close()

    def plot_age_vs_revenue(self, data):
        plt.figure(figsize=(8, 5))
        plt.scatter(data["age"], data["annual_revenue"])
        plt.title("Customer Age vs Annual Revenue")
        plt.xlabel("Age")
        plt.ylabel("Annual Revenue")
        plt.tight_layout()
        plt.savefig(os.path.join(
            self.output_dir, "age_vs_revenue.png"
        ))
        plt.close()

    def generate_all_charts(self, data):
        self.plot_customers_by_city(data)
        self.plot_age_distribution(data)
        self.plot_revenue_distribution(data)
        self.plot_revenue_by_city(data)
        self.plot_age_vs_revenue(data)

        print("All five EDA charts generated successfully.")