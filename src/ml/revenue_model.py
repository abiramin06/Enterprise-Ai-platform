from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


class RevenueModelTrainer:

    def __init__(self, file_path):
        self.file_path = file_path

    def train_models(self):
        df = pd.read_csv(self.file_path)

        # Target: monthly charges (revenue proxy)
        y = df["MonthlyCharges"]

        # Exclude IDs, target and cumulative charges
        X = df.drop(
            columns=["customerID", "MonthlyCharges", "TotalCharges"]
        )

        numeric_features = X.select_dtypes(
            include=["int64", "float64"]
        ).columns.tolist()

        categorical_features = X.select_dtypes(
            include=["object", "str"]
        ).columns.tolist()

        numeric_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])

        preprocessor = ColumnTransformer([
            ("numeric", numeric_pipeline, numeric_features),
            ("categorical", categorical_pipeline, categorical_features)
        ])

        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=0.2,
            random_state=42
        )

        models = {
            "Linear Regression": LinearRegression(),
            "Random Forest": RandomForestRegressor(
                n_estimators=200,
                random_state=42,
                n_jobs=-1
            )
        }

        results = {}
        best_model = None
        best_name = None
        best_mae = float("inf")

        for name, model in models.items():
            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("regressor", model)
            ])

            pipeline.fit(X_train, y_train)
            predictions = pipeline.predict(X_test)

            mae = mean_absolute_error(y_test, predictions)
            rmse = np.sqrt(mean_squared_error(y_test, predictions))
            r2 = r2_score(y_test, predictions)

            results[name] = {
                "MAE": mae,
                "RMSE": rmse,
                "R2": r2
            }

            print(f"\n===== {name} =====")
            print(f"MAE: {mae:.4f}")
            print(f"RMSE: {rmse:.4f}")
            print(f"R2 Score: {r2:.4f}")

            if mae < best_mae:
                best_mae = mae
                best_model = pipeline
                best_name = name

        Path("models").mkdir(exist_ok=True)
        joblib.dump(best_model, "models/revenue_model.joblib")

        print(f"\nBest Model: {best_name}")
        print("Saved: models/revenue_model.joblib")

        return results


if __name__ == "__main__":
    trainer = RevenueModelTrainer(
        "data/raw/telco_customer_churn.csv"
    )
    trainer.train_models()