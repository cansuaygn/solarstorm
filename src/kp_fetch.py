import requests
import pandas as pd
import os

API_KEY = "DEMO_KEY"

url = f"https://api.nasa.gov/DONKI/GST?startDate=2020-01-01&endDate=2024-01-01&api_key={API_KEY}"

r = requests.get(url)
data = r.json()

records = []

for storm in data:
    if "allKpIndex" in storm:
        for kp in storm["allKpIndex"]:
            records.append({
                "time": kp["observedTime"],
                "kp_index": kp["kpIndex"]
            })

df = pd.DataFrame(records)

base_dir = os.path.dirname(os.path.dirname(__file__))
path = os.path.join(base_dir, "data", "kp_data.csv")

df.to_csv(path, index=False)

print("kp data saved")