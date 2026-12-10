
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# 1. Load Dataset
df = pd.read_csv("stock_data.csv")

# 2. Preprocessing
df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").drop_duplicates().dropna()

# 3. Calculate Returns
df["Return"] = df["Close"].pct_change() * 100
df["MA_20"] = df["Close"].rolling(20).mean()
df["Target"] = df["Return"].shift(-1)
df.dropna(inplace=True)

# 4. Visualize Stock Prices
plt.plot(df["Date"], df["Close"])
plt.title("Stock Market Trends (2000-2020)")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.show()

# 5. Prepare Data
X = df[["Open", "High", "Low", "Close",
        "Volume", "MA_20", "Return"]]
y = df["Target"]

# 6. Train-Test Split (Time-based)
split = int(len(df) * 0.8)
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

# 7. Train Model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 8. Predict Returns
pred = model.predict(X_test)

# 9. Evaluate Model
print("MSE:", mean_squared_error(y_test, pred))
print("R2 Score:", r2_score(y_test, pred))

# 10. Actual vs Predicted Returns
plt.plot(y_test.values, label="Actual Returns")
plt.plot(pred, label="Predicted Returns")
plt.title("Stock Return Prediction")
plt.xlabel("Test Data")
plt.ylabel("Return (%)")
plt.legend()
plt.show()

# 11. Market Direction
print("Predicted Market Direction:",
      ["Up" if x >= 0 else "Down" for x in pred[-5:]])
