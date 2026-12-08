import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parents[2]


def update_customer_status(customer_id: str, status: str) -> dict:
    """Record a customer status update in a separate file."""

    if not customer_id or not customer_id.strip():
        raise ValueError("Customer ID cannot be empty.")

    allowed_statuses = {"active", "inactive", "review"}

    if status not in allowed_statuses:
        raise ValueError("Invalid customer status.")

    customer_file = BASE_DIR / "data" / "raw" / "customers.csv"

    if not customer_file.exists():
        raise FileNotFoundError("Customer dataset not found.")

    import pandas as pd

    customers = pd.read_csv(customer_file)

    customer = customers[
        customers["customer_id"] == customer_id.strip()
    ]

    if customer.empty:
        raise ValueError("Customer ID not found.")

    update_file = BASE_DIR / "data" / "processed" / "customer_status_updates.jsonl"
    update_file.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "customer_id": customer_id.strip(),
        "status": status,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    with open(update_file, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    return {
        "message": "Customer status update recorded.",
        "customer_id": customer_id.strip(),
        "status": status
    }