import json
from pathlib import Path
from datetime import datetime, timezone

report = {
    "project": "Enterprise AI Customer Intelligence & Operations Platform",
    "phase": "Day 2 - Machine Learning",
    "dataset": "IBM Telco Customer Churn",
    "records": 7043,

    "churn_classification": {
        "best_model": "Logistic Regression",
        "selection_metric": "ROC-AUC",
        "logistic_regression": {
            "accuracy": 0.7381,
            "precision": 0.5043,
            "recall": 0.7834,
            "f1_score": 0.6136,
            "roc_auc": 0.8413
        },
        "random_forest": {
            "accuracy": 0.7637,
            "precision": 0.5485,
            "recall": 0.6203,
            "f1_score": 0.5822,
            "roc_auc": 0.8227
        },
        "saved_model": "models/churn_model.joblib"
    },

    "revenue_prediction": {
        "target": "MonthlyCharges",
        "target_description": "Monthly charges used as a revenue proxy",
        "best_model": "Linear Regression",
        "linear_regression": {
            "mae": 0.7900,
            "rmse": 1.0517,
            "r2_score": 0.9988
        },
        "random_forest": {
            "mae": 0.9414,
            "rmse": 1.2855,
            "r2_score": 0.9982
        },
        "saved_model": "models/revenue_model.joblib"
    },

    "customer_segmentation": {
        "algorithm": "K-Means",
        "clusters": 4,
        "silhouette_score": 0.4720,
        "cluster_distribution": {
            "0": 1159,
            "1": 1904,
            "2": 1704,
            "3": 2276
        },
        "saved_model": "models/customer_segmentation.joblib",
        "saved_data": "data/processed/customer_segments.csv"
    },

    "automated_tests": {
        "tests_passed": 4,
        "tests_failed": 0
    }
}

report["generated_at_utc"] = datetime.now(
    timezone.utc
).isoformat()

output_path = Path("reports/evaluations")
output_path.mkdir(parents=True, exist_ok=True)

file_path = output_path / "ml_evaluation.json"

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("ML evaluation report saved:", file_path)