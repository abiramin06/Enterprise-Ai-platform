import logging
from pathlib import Path

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report
)

from src.ml.data_preprocessing import MLDataPreprocessor

logger = logging.getLogger(__name__)


class ChurnModelTrainer:

    def __init__(self, file_path):
        self.processor = MLDataPreprocessor(file_path)
        self.models = {}

    def train_models(self):
        X, y = self.processor.prepare_data()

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
            random_state=42,
            stratify=y
        )

        self.models = {
            "Logistic Regression": LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            ),
            "Random Forest": RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                class_weight="balanced",
                n_jobs=-1
            )
        }

        results = {}
        best_auc = -1
        best_model = None
        best_name = None

        for name, model in self.models.items():
            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("classifier", model)
            ])

            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)
            probabilities = pipeline.predict_proba(X_test)[:, 1]

            metrics = {
                "accuracy": accuracy_score(y_test, predictions),
                "precision": precision_score(
                    y_test, predictions, zero_division=0
                ),
                "recall": recall_score(
                    y_test, predictions, zero_division=0
                ),
                "f1_score": f1_score(
                    y_test, predictions, zero_division=0
                ),
                "roc_auc": roc_auc_score(y_test, probabilities)
            }

            results[name] = metrics

            print(f"\n===== {name} =====")
            for metric, value in metrics.items():
                print(f"{metric}: {value:.4f}")

            print("\nClassification Report:")
            print(classification_report(y_test, predictions))

            if metrics["roc_auc"] > best_auc:
                best_auc = metrics["roc_auc"]
                best_model = pipeline
                best_name = name

        Path("models").mkdir(exist_ok=True)

        joblib.dump(best_model, "models/churn_model.joblib")

        print(f"\nBest Model: {best_name}")
        print(f"Best ROC-AUC: {best_auc:.4f}")
        print("Model saved: models/churn_model.joblib")

        return results


if __name__ == "__main__":
    trainer = ChurnModelTrainer(
        "data/raw/telco_customer_churn.csv"
    )
    trainer.train_models()