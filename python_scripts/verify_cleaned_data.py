import pandas as pd

# Load cleaned data
df = pd.read_csv(
    "output/cleaned_data.csv",
    parse_dates=["order_date", "ship_date"]
)

print("CLEANED DATA VERIFICATION")
print("-------------------------")

# Check dataset size
print("\nDataset shape:")
print(df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check date columns
print("\nDate columns:")
print(df[["order_date", "ship_date"]].dtypes)

# Check date range
print("\nOrder date range:")
print("Start:", df["order_date"].min())
print("End:", df["order_date"].max())

print("\nVerification completed!")