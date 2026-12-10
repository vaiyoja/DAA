
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Load Dataset
df = pd.read_csv("train.csv")

# 2. Preprocessing
df = df[["Pclass", "Sex", "Age", "SibSp", "Parch",
         "Fare", "Embarked", "Survived"]]

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Fare"] = df["Fare"].fillna(df["Fare"].median())

# 3. Convert Categorical Data
le = LabelEncoder()
df["Sex"] = le.fit_transform(df["Sex"])
df["Embarked"] = le.fit_transform(df["Embarked"])

# 4. Separate Features and Target
X = df.drop("Survived", axis=1)
y = df["Survived"]

# 5. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train Random Forest Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 7. Prediction
y_pred = model.predict(X_test)

# 8. Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# 9. Survival Visualization
df["Survival Status"] = df["Survived"].map({
    0: "Not Survived", 1: "Survived"
})

df["Survival Status"].value_counts().plot(kind="bar")
plt.title("Titanic Survival Analysis")
plt.xlabel("Survival Status")
plt.ylabel("Number of Passengers")
plt.show()
