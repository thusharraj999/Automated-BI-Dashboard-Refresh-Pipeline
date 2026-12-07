
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database credentials
load_dotenv()

# Read connection details
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")

# Create MySQL connection
engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM sample")
        )
        total_records = result.scalar()

        print("MySQL connection successful!")
        print("Database:", database)
        print("Total records:", total_records)

except Exception as e:
    print("Connection failed:")
    print(e)
