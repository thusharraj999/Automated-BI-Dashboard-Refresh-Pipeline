import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Load environment variables
load_dotenv()

# Connect to MySQL
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Load cleaned CSV
df = pd.read_csv("output/cleaned_data.csv")

# Load data into MySQL
df.to_sql(
    name="cleaned_superstore",
    con=engine,
    if_exists="replace",
    index=False
)

print("DATA LOADED SUCCESSFULLY!")
print("Total rows loaded:", len(df))
print("Total columns loaded:", len(df.columns))
print("MySQL table: cleaned_superstore")

engine.dispose()