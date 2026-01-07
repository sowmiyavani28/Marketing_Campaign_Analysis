import pandas as pd
import sqlite3
from pathlib import Path

# Project root (current folder)
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "marketing.db"

print("Looking for CSV at:", DATA_DIR)

# Load CSV
df = pd.read_csv(DATA_DIR / "final_marketing_data.csv")

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)

# Load data into table
df.to_sql("customers", conn, if_exists="replace", index=False)

conn.close()

print("✅ Data loaded into SQLite successfully")


