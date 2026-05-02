import requests
import pandas as pd

API_KEY = "DEMO_KEY"

URL = f"https://api.nasa.gov/DONKI/FLR?startDate=2020-01-01&endDate=2024-01-01&api_key={API_KEY}"

def fetch_solar_flares():
    response = requests.get(URL)
    data = response.json()

    df = pd.json_normalize(data)

    # sadece gerekli kolonlar
    columns = [
        "classType",
        "beginTime",
        "peakTime",
        "endTime",
        "sourceLocation"
    ]

    df = df[columns]

    return df


if __name__ == "__main__":
    df = fetch_solar_flares()
    df.to_csv("../solar_flares.csv", index=False)
    print("Veri kaydedildi.")