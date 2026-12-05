import os
import joblib
import pandas as pd

from src.ml.data_preprocessing import MLDataPreprocessor
from src.ml.churn_model import ChurnModelTrainer
from src.ml.revenue_model import RevenueModelTrainer
from src.ml.customer_segmentation import CustomerSegmentation


DATA_PATH = "data/raw/telco_customer_churn.csv"


def test_preprocessing():
    processor = MLDataPreprocessor(DATA_PATH)
    X, y = processor.prepare_data()

    assert len(X) == 7043
    assert len(y) == 7043
    assert X.isnull().sum().sum() == 0
    assert set(y.unique()) == {0, 1}


def test_churn_model_training():
    trainer = ChurnModelTrainer(DATA_PATH)
    results = trainer.train_models()

    assert "Logistic Regression" in results
    assert "Random Forest" in results
    assert os.path.exists("models/churn_model.joblib")


def test_revenue_model_training():
    trainer = RevenueModelTrainer(DATA_PATH)
    results = trainer.train_models()

    assert "Linear Regression" in results
    assert "Random Forest" in results
    assert os.path.exists("models/revenue_model.joblib")


def test_customer_segmentation():
    segmentation = CustomerSegmentation(DATA_PATH)
    df = segmentation.run_segmentation()

    assert len(df) == 7043
    assert "Cluster" in df.columns
    assert df["Cluster"].nunique() == 4

    assert os.path.exists(
        "models/customer_segmentation.joblib"
    )
    assert os.path.exists(
        "models/segmentation_scaler.joblib"
    )
    assert os.path.exists(
        "data/processed/customer_segments.csv"
    )