
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Raw dataset path
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"

# Load raw dataset
df = pd.read_excel(RAW_FILE)

print("Raw dataset loaded successfully!")

print("\nOriginal dataset shape:")
print(df.shape)

print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nDuplicate records before cleaning:")
print(df.duplicated().sum())


# Step 1: Remove duplicate records
df = df.drop_duplicates()

print("\nDuplicates removed successfully!")
print("Shape after removing duplicates:", df.shape)


# Step 2: Remove records with missing CustomerID
df = df.dropna(subset=["CustomerID"])

print("\nMissing CustomerID records removed!")
print("Shape after removing missing CustomerID:", df.shape)


# Step 3: Remove records with missing Description
df = df.dropna(subset=["Description"])

print("\nMissing Description records removed!")
print("Shape after removing missing Description:", df.shape)


# Step 4: Remove records with zero or negative Quantity
df = df[df["Quantity"] > 0]

print("\nInvalid Quantity records removed!")
print("Shape after Quantity filtering:", df.shape)


# Step 5: Remove records with zero or negative UnitPrice
df = df[df["UnitPrice"] > 0]

print("\nInvalid UnitPrice records removed!")
print("Shape after UnitPrice filtering:", df.shape)



# Step 6: Remove cancelled invoices

# Convert InvoiceNo to string
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Count cancelled invoices before removal
print("\nCancelled invoices found:")
print(df["InvoiceNo"].str.startswith("C").sum())

# Remove cancelled invoices
df = df[~df["InvoiceNo"].str.startswith("C")]

print("\nCancelled invoices removed!")
print("Shape after removing cancelled invoices:", df.shape)


# Step 7: Save cleaned dataset

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "cleaned_online_retail.csv"

df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned dataset saved successfully!")
print(f"File location: {OUTPUT_FILE}")


# Step 8: Verify cleaned dataset

cleaned_df = pd.read_csv(OUTPUT_FILE)

print("\nCleaned dataset verification:")
print("Total rows:", cleaned_df.shape[0])
print("Total columns:", cleaned_df.shape[1])

print("\nFirst 5 rows of cleaned dataset:")
print(cleaned_df.head())