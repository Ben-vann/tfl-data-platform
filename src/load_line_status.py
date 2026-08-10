import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

# Connect to PostgreSQL using .env
engine = create_engine(
    os.getenv("DATABASE_URL")
)

# Read processed CSV
df = pd.read_csv(
    "data/processed/line_status.csv",
    parse_dates=["captured_at"]
)

# Get existing observations from PostgreSQL
with engine.connect() as connection:
    existing = pd.read_sql(
        text("""
            SELECT captured_at, line_id
            FROM line_status
        """),
        connection
    )

# Make sure both sides use the same datetime type
existing["captured_at"] = pd.to_datetime(
    existing["captured_at"]
)

df["captured_at"] = pd.to_datetime(
    df["captured_at"]
)

# Remove rows that already exist in PostgreSQL
new_rows = (
    df.merge(
        existing,
        on=["captured_at", "line_id"],
        how="left",
        indicator=True
    )
    .query('_merge == "left_only"')
    .drop(columns=["_merge"])
)

# Load only new rows
if not new_rows.empty:

    new_rows.to_sql(
        "line_status",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(new_rows)} new rows.")

else:

    print("No new rows to load.")