import json
from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


class SentimentAnalyzer:

    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                stop_words="english",
                ngram_range=(1, 2)
            )),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            ))
        ])

    def load_data(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            tickets = json.load(file)

        data = pd.DataFrame(tickets)

        required_columns = {"message", "sentiment"}

        if not required_columns.issubset(data.columns):
            raise ValueError(
                "Dataset must contain message and sentiment columns."
            )
        data = data.dropna(subset=["message"])
        data["message"] = data["message"].astype(str).str.strip()
        data = data[data["message"] != ""]

        return data

    def train(self, data):
        X = data["message"]
        y = data["sentiment"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.33,
            random_state=42,
            stratify=y
        )

        self.model.fit(X_train, y_train)

        predictions = self.model.predict(X_test)

        print("Sentiment Model Accuracy:",
              accuracy_score(y_test, predictions))

        print("\nClassification Report:")
        print(classification_report(
            y_test,
            predictions,
            zero_division=0
        ))

    def predict(self, message):
        if not message or not message.strip():
            raise ValueError("Message cannot be empty.")

        return self.model.predict([message])[0]

    def save_model(self, file_path):
        Path(file_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        joblib.dump(self.model, file_path)
        print(f"Model saved to {file_path}")


if __name__ == "__main__":
    analyzer = SentimentAnalyzer()

    dataset_path = "data/raw/customer_sentiment.json"
    model_path = "models/sentiment_model.joblib"

    tickets = analyzer.load_data(dataset_path)

    if "sentiment" not in tickets.columns:
        raise ValueError(
            "Dataset does not contain sentiment labels. "
            "Please prepare labeled sentiment data before training."
        )

    print("Total tickets:", len(tickets))

    analyzer.train(tickets)
    analyzer.save_model(model_path)