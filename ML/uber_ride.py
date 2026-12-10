
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. Load Dataset
df = pd.read_csv("uber.csv")

# 2. Preprocessing
df.dropna(inplace=True)
df = df[df["fare_amount"] > 0]

# 3. Calculate Distance
def distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(
        np.radians, [lat1, lon1, lat2, lon2]
    )
    return 6371 * 2 * np.arcsin(np.sqrt(
        np.sin((lat2-lat1)/2)**2 +
        np.cos(lat1)*np.cos(lat2)*
        np.sin((lon2-lon1)/2)**2
    ))

df["distance"] = distance(
    df["pickup_latitude"], df["pickup_longitude"],
    df["dropoff_latitude"], df["dropoff_longitude"]
)

# 4. Select Features
X = df[["distance", "passenger_count"]]
y = df["fare_amount"]

# 5. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train Model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Predict Fare
pred = model.predict(X_test)

# 8. Evaluate Model
print("MSE:", mean_squared_error(y_test, pred))
print("R2 Score:", r2_score(y_test, pred))

# 9. Visualize Results
plt.scatter(y_test, pred)
plt.xlabel("Actual Fare")
plt.ylabel("Predicted Fare")
plt.title("Uber Fare Prediction")
plt.show()