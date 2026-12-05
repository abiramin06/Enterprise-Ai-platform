import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


class TicketClassifier:
    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                stop_words="english",
                ngram_range=(1, 2)
            )),
            ("classifier", LogisticRegression(
                max_iter=1000,
                random_state=42
            ))
        ])

    def load_data(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            tickets = json.load(file)

        data = pd.DataFrame(tickets)

        required_columns = {"message", "category"}
        if not required_columns.issubset(data.columns):
            raise ValueError("Dataset must contain message and category columns.")

        data = data.dropna(subset=["message", "category"])
        data["message"] = data["message"].astype(str).str.strip()
        data = data[data["message"] != ""]

        return data

    def train(self, data):
        X = data["message"]
        y = data["category"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.33,
            random_state=42,
            stratify=y
        )

        self.model.fit(X_train, y_train)

        predictions = self.model.predict(X_test)

        print("Accuracy:", accuracy_score(y_test, predictions))
        print("\nClassification Report:")
        print(classification_report(
            y_test,
            predictions,
            zero_division=0
        ))

    def predict(self, message):
        if not message or not message.strip():
            raise ValueError("Ticket message cannot be empty.")

        category = self.model.predict([message])[0]
        return category

    def save_model(self, file_path):
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, file_path)
        print(f"Model saved to {file_path}")


if __name__ == "__main__":
    classifier = TicketClassifier()

    dataset_path = "data/raw/customer_support_nlp.json"
    model_path = "models/ticket_classifier.joblib"

    tickets = classifier.load_data(dataset_path)
    print("Total tickets:", len(tickets))

    classifier.train(tickets)
    classifier.save_model(model_path)