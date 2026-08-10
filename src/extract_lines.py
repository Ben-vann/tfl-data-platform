import requests
import pandas as pd
from datetime import datetime


def get_line_status():
    url = "https://api.tfl.gov.uk/Line/Mode/tube/Status"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    records = []

    captured_at = datetime.now()

    for line in data:
        status = line["lineStatuses"][0]

        records.append({
            "captured_at": captured_at,
            "line_id": line["id"],
            "line_name": line["name"],
            "status_severity": status["statusSeverity"],
            "status_description": status["statusSeverityDescription"]
        })

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = get_line_status()
    print(df)