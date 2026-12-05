from src.ml.data_preprocessing import MLDataPreprocessor

processor = MLDataPreprocessor(
    "data/raw/telco_customer_churn.csv"
)

X, y = processor.prepare_data()

print("FEATURE SHAPE:", X.shape)
print("TARGET SHAPE:", y.shape)
print("\nTARGET DISTRIBUTION:")
print(y.value_counts())
print("\nDATA TYPES:")
print(X.dtypes)
print("\nMISSING VALUES:")
print(X.isnull().sum().sum())
print("\nCHURN VALUES:")
print(y.unique())