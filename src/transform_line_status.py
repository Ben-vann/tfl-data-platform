import json
import pandas as pd
from pathlib import Path


# Paths
raw_folder = Path("data/raw")
output_file = Path("data/processed/line_status.csv")


# Find latest raw JSON
raw_files = sorted(raw_folder.glob("line_status_*.json"))

if not raw_files:
    raise FileNotFoundError("No raw line status JSON files found.")

latest_file = raw_files[-1]

print(f"Processing: {latest_file}")


# Load latest raw JSON
with open(latest_file) as f:
    raw = json.load(f)


# Convert API response to records
records = []

for line in raw["data"]:

    status = line["lineStatuses"][0]

    records.append({
        "captured_at": raw["extracted_at"],
        "line_id": line["id"],
        "line_name": line["name"],
        "status_code": status["statusSeverity"],
        "status_description": status["statusSeverityDescription"],
        "reason": status.get("reason")
    })


new_df = pd.DataFrame(records)


# Make captured_at consistently datetime
new_df["captured_at"] = pd.to_datetime(
    new_df["captured_at"]
)


# If processed CSV already exists, read it
if output_file.exists():

    existing_df = pd.read_csv(
        output_file,
        parse_dates=["captured_at"]
    )

    # Make absolutely sure both sides use datetime
    existing_df["captured_at"] = pd.to_datetime(
        existing_df["captured_at"]
    )

    # Check whether this extraction already exists
    already_exists = (
        existing_df["captured_at"] == new_df["captured_at"].iloc[0]
    ).any()

    if already_exists:

        print("This extraction is already in the processed CSV.")
        print("Nothing to add.")

    else:

        # Append the new extraction
        df = pd.concat(
            [existing_df, new_df],
            ignore_index=True
        )

        df.to_csv(
            output_file,
            index=False
        )

        print(f"Added {len(new_df)} new records.")

else:

    # First extraction
    new_df.to_csv(
        output_file,
        index=False
    )

    print(f"Created processed CSV with {len(new_df)} records.")


print("Transformation complete.")