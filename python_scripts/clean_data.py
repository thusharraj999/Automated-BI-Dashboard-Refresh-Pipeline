
import pandas as pd

# Load raw data
df = pd.read_csv("output/raw_data.csv")

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

# Convert Postal Code to text
df["Postal Code"] = df["Postal Code"].astype("string")

# Rename columns to clean names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# Save cleaned data
df.to_csv("output/cleaned_data.csv", index=False)

print("DATA CLEANING COMPLETED")
print("-----------------------")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("\nUpdated data types:")
print(df.dtypes)
print("\nCleaned file saved: output/cleaned_data.csv")
