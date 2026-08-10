import requests
import json
from datetime import datetime
from pathlib import Path


url = "https://api.tfl.gov.uk/Line/Mode/tube/Status"

response = requests.get(url)
response.raise_for_status()

data = response.json()

raw_data = {
    "extracted_at": datetime.now().isoformat(),
    "source": url,
    "data": data
}

output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

filename = output_folder / f"line_status_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

with open(filename, "w") as f:
    json.dump(raw_data, f, indent=2)

print(f"Saved {filename}")
print(f"Number of lines extracted: {len(data)}")