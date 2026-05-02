import pandas as pd
import os
from sklearn.model_selection import train_test_split

# path
base_dir = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(base_dir, "data", "processed_flares.csv")

df = pd.read_csv(data_path)
# FEATURES / TARGET

X = df[[
    "flare_strength",
    "duration_minutes"
]]

y = df["kp_future"] 

# SPLIT

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Train size:", len(X_train))
print("Test size:", len(X_test))

print(df.columns)


from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)

#tahmin
pred = model.predict(X_test)

#metrikler
from sklearn.metrics import mean_absolute_error, r2_score
print("MAE:", mean_absolute_error(y_test, pred))
print("R2:", r2_score(y_test, pred))
#overfitting
print("Train score:", model.score(X_train, y_train))
print("Test score:", model.score(X_test, y_test))

#görsellestirme
import matplotlib.pyplot as plt
plt.scatter(y_test, pred)
plt.xlabel("Actual")
plt.ylabel("Predicted")
plt.title("Actual vs Predicted")
plt.show()

X = df[[
    "flare_strength",
    "duration_minutes",
    "kp_index" 
]]