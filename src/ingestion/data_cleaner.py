import pandas as pd
import logging


logger = logging.getLogger(__name__)


class DataCleaner:
    """
    Cleans enterprise datasets by handling
    missing values, duplicates and data types.
    """

    def clean_data(self, data: pd.DataFrame) -> pd.DataFrame:

        cleaned_data = data.copy()

        # Remove duplicate records
        duplicate_count = cleaned_data.duplicated().sum()

        cleaned_data = cleaned_data.drop_duplicates()

        logger.info("Removed %d duplicate rows", duplicate_count)

        # Handle missing values
        for column in cleaned_data.columns:

            if pd.api.types.is_numeric_dtype(cleaned_data[column]):
                cleaned_data[column] = cleaned_data[column].fillna(
                    cleaned_data[column].median()
                )

            else:
                mode_values = cleaned_data[column].mode()

                if not mode_values.empty:
                    cleaned_data[column] = cleaned_data[column].fillna(
                        mode_values.iloc[0]
                    )
                else:
                    cleaned_data[column] = cleaned_data[column].fillna(
                        "Unknown"
                    )

        for column in cleaned_data.select_dtypes(
            include=["object","string"]
        ).columns:

            cleaned_data[column] = (
                cleaned_data[column]
                .astype("string")
                .str.strip()
            )

        logger.info("Data cleaning completed")

        return cleaned_data