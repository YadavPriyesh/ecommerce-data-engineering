
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset path
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"

# Load the Excel dataset
df = pd.read_excel(DATA_FILE)

# Display first 5 rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Display dataset information
print("\nDataset information:")
df.info()

# Display basic statistics
print("\nBasic statistical summary:")
print(df.describe())



import json

# Generate data quality report
quality_report = {
    "total_rows": int(df.shape[0]),
    "total_columns": int(df.shape[1]),
    "missing_values": {
        col: int(count)
        for col, count in df.isnull().sum().items()
    },
    "duplicate_rows": int(df.duplicated().sum()),
    "column_data_types": {
        col: str(dtype)
        for col, dtype in df.dtypes.items()
    }
}

# Save report as JSON
REPORT_FILE = PROJECT_ROOT / "data" / "reports" / "data_quality_report.json"

with open(REPORT_FILE, "w") as file:
    json.dump(quality_report, file, indent=4)

print(f"\nData quality report saved at: {REPORT_FILE}")
