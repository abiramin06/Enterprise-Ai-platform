from pathlib import Path

import joblib
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


class CustomerSegmentation:

    def __init__(self, file_path):
        self.file_path = file_path

    def run_segmentation(self):
        df = pd.read_csv(self.file_path)

        df["TotalCharges"] = pd.to_numeric(
            df["TotalCharges"], errors="coerce"
        )

        df["TotalCharges"] = df["TotalCharges"].fillna(
            df["TotalCharges"].median()
        )

        features = df[
            ["tenure", "MonthlyCharges", "TotalCharges"]
        ]

        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(features)

        model = KMeans(
            n_clusters=4,
            random_state=42,
            n_init=10
        )

        clusters = model.fit_predict(scaled_data)

        df["Cluster"] = clusters

        score = silhouette_score(
            scaled_data, clusters
        )

        print("CUSTOMER SEGMENTATION COMPLETED")
        print("\nCluster Distribution:")
        print(df["Cluster"].value_counts().sort_index())

        print("\nCluster Summary:")
        print(
            df.groupby("Cluster")[
                ["tenure", "MonthlyCharges", "TotalCharges"]
            ].mean().round(2)
        )

        print(f"\nSilhouette Score: {score:.4f}")

        Path("models").mkdir(exist_ok=True)
        Path("data/processed").mkdir(
            parents=True, exist_ok=True
        )

        joblib.dump(model, "models/customer_segmentation.joblib")
        joblib.dump(scaler, "models/segmentation_scaler.joblib")

        df.to_csv(
            "data/processed/customer_segments.csv",
            index=False
        )

        print("\nSaved:")
        print("models/customer_segmentation.joblib")
        print("models/segmentation_scaler.joblib")
        print("data/processed/customer_segments.csv")

        return df


if __name__ == "__main__":
    segmentation = CustomerSegmentation(
        "data/raw/telco_customer_churn.csv"
    )
    segmentation.run_segmentation()