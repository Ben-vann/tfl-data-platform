import requests
import pandas as pd

url = "https://api.tfl.gov.uk/Line/Mode/tube"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data)

print(df.head())
print(df.columns)