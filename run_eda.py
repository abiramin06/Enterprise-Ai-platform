from src.ingestion.data_loader import DataLoader
from src.ingestion.data_cleaner import DataCleaner
from src.analytics.visualizer import DataVisualizer
from src.analytics.eda_report import EDAReport


def main():
    # Load customer data
    loader = DataLoader()
    data = loader.load_data("data/raw/customers.csv")

    # Clean customer data
    cleaner = DataCleaner()
    cleaned_data = cleaner.clean_data(data)

    # Generate EDA charts
    visualizer = DataVisualizer()
    visualizer.generate_all_charts(cleaned_data)
    report = EDAReport()
    report.generate_report(cleaned_data)


if __name__ == "__main__":
    main()