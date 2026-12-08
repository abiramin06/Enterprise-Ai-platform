import os
import joblib

MODEL_PATH = "models/sentiment_model.joblib"


def test_sentiment_model_exists():
    assert os.path.exists(MODEL_PATH)


def test_sentiment_predictions():
    model = joblib.load(MODEL_PATH)

    messages = [
        "I am very happy with your service",
        "I am frustrated because my payment failed",
        "Please explain my subscription plan"
    ]

    predictions = model.predict(messages)

    assert predictions[0] == "Positive"
    assert predictions[1] == "Negative"
    assert predictions[2] == "Neutral"