import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)


class MLDataPreprocessor:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load_data(self):
        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.file_path}"
            )

        df = pd.read_csv(self.file_path)
        logger.info("Dataset loaded: %s rows", len(df))
        return df

    def clean_data(self, df):
        df = df.copy()

        # Remove customer ID because it is not a predictive feature
        df = df.drop(columns=["customerID"], errors="ignore")

        # Convert TotalCharges from text to numeric
        df["TotalCharges"] = pd.to_numeric(
            df["TotalCharges"], errors="coerce"
        )

        # Fill the 11 blank values with the median
        df["TotalCharges"] = df["TotalCharges"].fillna(
            df["TotalCharges"].median()
        )

        # Convert target labels to numeric
        df["Churn"] = df["Churn"].map({
            "No": 0,
            "Yes": 1
        })

        if df["Churn"].isnull().any():
            raise ValueError("Unexpected values found in Churn column")

        logger.info("Data preprocessing completed")
        return df

    def prepare_data(self):
        df = self.load_data()
        df = self.clean_data(df)

        X = df.drop(columns=["Churn"])
        y = df["Churn"]

        return X, y