
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Load database credentials
load_dotenv()

# Create database connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Extract data from MySQL
query = "SELECT * FROM sample"

df = pd.read_sql(query, engine)

# Display extracted data
print("Data extraction successful!")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print(df.head())

# Save extracted data
output_path = "output/raw_data.csv"
df.to_csv(output_path, index=False)

print("Data saved successfully!")
print("Saved to:", output_path)

engine.dispose()

