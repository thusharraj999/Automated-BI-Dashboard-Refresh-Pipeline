
import pandas as pd

# Load extracted data
df = pd.read_csv("output/raw_data.csv")

print("DATA QUALITY REPORT")
print("-------------------")

# Dataset size
print("\nDataset shape:")
print(df.shape)

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Data types
print("\nColumn data types:")
print(df.dtypes)

# Date columns
print("\nDate samples:")
print(df[["Order Date", "Ship Date"]].head())

