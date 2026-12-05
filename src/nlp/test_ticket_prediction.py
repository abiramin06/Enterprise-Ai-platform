import joblib

model = joblib.load("models/ticket_classifier.joblib")

test_messages = [
    "My payment was deducted twice from my bank account.",
    "I cannot open the application because it keeps crashing.",
    "I want to know more about your subscription plans."
]

for message in test_messages:
    prediction = model.predict([message])[0]

    print("\nCustomer Message:", message)
    print("Predicted Category:", prediction)