import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# path
base_dir = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(base_dir, "data", "processed_flares.csv")

df = pd.read_csv(data_path)

# CORRELATION
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True
)

plt.title("Correlation Matrix")
plt.show()

# SCATTER
sns.scatterplot(
    x="flare_strength",
    y="kp_index",
    data=df
)

plt.title("Flare Strength vs Kp Index")
plt.show()

# DURATION EFFECT
sns.scatterplot(
    x="duration_minutes",
    y="kp_index",
    data=df
)

plt.title("Duration vs Kp Index")
plt.show()