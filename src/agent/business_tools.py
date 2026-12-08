from pathlib import Path

import joblib
import pandas as pd

from src.rag.rag_assistant import RAGAssistant
from src.nlp.ticket_classifier import TicketClassifier
from src.document_ai.document_analyzer import DocumentAnalyzer
from src.analytics.aggregator import DataAggregator


BASE_DIR = Path(__file__).resolve().parents[2]


def search_knowledge_base(question: str) -> str:
    """Search company documents and return an answer with citations."""
    assistant = RAGAssistant()
    return assistant.ask(question)


def classify_support_ticket(message: str) -> str:
    """Predict the category of a customer support ticket."""
    if not message or not message.strip():
        raise ValueError("Ticket message cannot be empty.")

    model_path = BASE_DIR / "models" / "ticket_classifier.joblib"

    if not model_path.exists():
        raise FileNotFoundError("Ticket classification model not found.")

    classifier = TicketClassifier()
    classifier.model = joblib.load(model_path)

    return str(classifier.predict(message))


def analyze_business_document(file_path: str) -> dict:
    """Extract information only from approved business documents."""

    allowed_dir = (BASE_DIR / "data" / "raw" / "documents").resolve()
    document_path = Path(file_path).resolve()

    if not document_path.is_relative_to(allowed_dir):
        raise ValueError("Access is restricted to the business documents folder.")

    if not document_path.is_file():
        raise FileNotFoundError("Document file not found.")

    if document_path.suffix.lower() not in {".txt", ".pdf", ".docx"}:
        raise ValueError("Unsupported document format.")

    analyzer = DocumentAnalyzer()
    return analyzer.analyze_document(str(document_path))

def get_customer_summary() -> dict:
    """Return overall customer and revenue statistics."""
    customer_file = BASE_DIR / "data" / "raw" / "customers.csv"

    if not customer_file.exists():
        raise FileNotFoundError("Customer dataset not found.")

    data = pd.read_csv(customer_file)
    aggregator = DataAggregator()

    return aggregator.get_customer_summary(data)


def get_city_summary() -> list:
    """Return customer count and revenue grouped by city."""
    customer_file = BASE_DIR / "data" / "raw" / "customers.csv"

    if not customer_file.exists():
        raise FileNotFoundError("Customer dataset not found.")

    data = pd.read_csv(customer_file)
    aggregator = DataAggregator()

    result = aggregator.get_city_summary(data)
    return result.to_dict(orient="records")

def predict_customer_churn(customer_id: str) -> dict:
    """Predict churn risk for a customer in the Telco dataset."""

    if not customer_id or not customer_id.strip():
        raise ValueError("Customer ID cannot be empty.")

    data_file = BASE_DIR / "data" / "raw" / "telco_customer_churn.csv"
    model_file = BASE_DIR / "models" / "churn_model.joblib"

    if not data_file.exists():
        raise FileNotFoundError("Telco customer dataset not found.")

    if not model_file.exists():
        raise FileNotFoundError("Churn model not found.")

    data = pd.read_csv(data_file)

    customer = data[
        data["customerID"] == customer_id.strip()
    ]

    if customer.empty:
        raise ValueError("Customer ID not found in the dataset.")

    features = customer.drop(
        columns=["customerID", "Churn"],
        errors="ignore"
    ).copy()

    features["TotalCharges"] = pd.to_numeric(
        features["TotalCharges"],
        errors="coerce"
    )

    model = joblib.load(model_file)

    prediction = int(model.predict(features)[0])
    probabilities = model.predict_proba(features)[0]

    return {
        "customer_id": customer_id,
        "churn_prediction": "Yes" if prediction == 1 else "No",
        "churn_probability": round(float(probabilities[1]), 4),
        "retention_probability": round(float(probabilities[0]), 4)
    }