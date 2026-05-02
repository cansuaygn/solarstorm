import pandas as pd
import os

# path
base_dir = os.path.dirname(os.path.dirname(__file__))

# -------------------------
# FLARE DATA
# -------------------------
data_path = os.path.join(base_dir, "data", "solar_flares.csv")
df = pd.read_csv(data_path)

df["beginTime"] = pd.to_datetime(df["beginTime"])
df["endTime"] = pd.to_datetime(df["endTime"])

# duration
df["duration_minutes"] = (
    df["endTime"] - df["beginTime"]
).dt.total_seconds() / 60

# strength
mapping = {
    "C": 1,
    "M": 5,
    "X": 10
}

df["flare_strength"] = df["classType"].str[0].map(mapping)

df = df.dropna(subset=["duration_minutes", "flare_strength"])

# -------------------------
# KP DATA
# -------------------------
kp_path = os.path.join(base_dir, "data", "kp_data.csv")
kp_df = pd.read_csv(kp_path)

kp_df["time"] = pd.to_datetime(kp_df["time"])

# -------------------------
# MERGE
# -------------------------
df["date"] = df["beginTime"].dt.date
kp_df["date"] = kp_df["time"].dt.date

df = pd.merge(df, kp_df, on="date", how="left")

# kp olmayanları at
df = df.dropna(subset=["kp_index"])
df["kp_future"] = df["kp_index"].shift(-1)
df = df.dropna(subset=["kp_future"])
# -------------------------
# SAVE (EN SON!)
# -------------------------
output_path = os.path.join(base_dir, "data", "processed_flares.csv")
df.to_csv(output_path, index=False)

print("Processed data saved WITH KP.")