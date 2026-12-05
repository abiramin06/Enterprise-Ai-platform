import pandas as pd
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class DataLoader:
    """
    Loads structured enterprise data
    from CSV, Excel and JSON files.
    """

    def __init__(self):
        self.supported_formats = [".csv", ".xlsx", ".xls", ".json"]

    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        Load data based on the file extension.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        extension = path.suffix.lower()

        if extension not in self.supported_formats:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        try:
            if extension == ".csv":
                data = pd.read_csv(path)

            elif extension in [".xlsx", ".xls"]:
                data = pd.read_excel(path)

            elif extension == ".json":
                data = pd.read_json(path)

            logging.info(
                "Successfully loaded %s with %d records",
                path.name,
                len(data)
            )

            return data

        except (pd.errors.ParserError, ValueError, OSError) as error:
            logging.error(
                "Failed to load %s: %s",
                path.name,
                error
            )
            raise

    def get_data_summary(self, data: pd.DataFrame) -> dict:
        """
        Return basic information about the dataset.
        """

        return {
            "total_rows": len(data),
            "total_columns": len(data.columns),
            "column_names": data.columns.tolist(),
            "missing_values": data.isnull().sum().to_dict(),
            "duplicate_rows": int(data.duplicated().sum())
        }