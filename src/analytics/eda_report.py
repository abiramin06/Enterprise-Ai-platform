import os


class EDAReport:
    """Generates a text-based exploratory data analysis report."""

    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_report(self, data):
        report_path = os.path.join(
            self.output_dir, "eda_report.txt"
        )

        with open(report_path, "w", encoding="utf-8") as file:
            file.write("ENTERPRISE AI PLATFORM - EDA REPORT\n")
            file.write("=" * 45 + "\n\n")

            file.write("1. DATASET OVERVIEW\n")
            file.write(f"Total Records: {len(data)}\n")
            file.write(f"Total Columns: {len(data.columns)}\n")
            file.write(
                f"Column Names: {', '.join(data.columns)}\n\n"
            )

            file.write("2. MISSING VALUES\n")
            file.write(
                data.isnull().sum().to_string() + "\n\n"
            )

            file.write("3. DUPLICATE RECORDS\n")
            file.write(
                f"Duplicate Rows: {data.duplicated().sum()}\n\n"
            )

            file.write("4. NUMERICAL SUMMARY\n")
            file.write(
                data.describe().to_string() + "\n\n"
            )

            file.write("5. CITY-WISE CUSTOMER COUNT\n")
            file.write(
                data.groupby("city")["customer_id"]
                .count().to_string() + "\n\n"
            )

            file.write("6. CITY-WISE REVENUE\n")
            file.write(
                data.groupby("city")["annual_revenue"]
                .sum().to_string() + "\n\n"
            )

        print(f"EDA report saved: {report_path}")