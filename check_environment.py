import sys

print("=" * 50)
print("ENTERPRISE AI PLATFORM")
print("ENVIRONMENT VERIFICATION")
print("=" * 50)

print("Python Version:", sys.version)

libraries = [
    "numpy",
    "pandas",
    "matplotlib",
    "sklearn",
    "xgboost",
    "torch",
    "transformers",
    "fastapi",
    "sentence_transformers",
    "ragas",
    "fitz",
    "openai",
    "google.genai",
]

for library in libraries:
    try:
        __import__(library)
        print(f"[SUCCESS] {library}")
    except Exception as error:
        print(f"[FAILED] {library}: {error}")

print("=" * 50)
print("Verification completed.")