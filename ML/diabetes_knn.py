
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix, accuracy_score, precision_score,
    recall_score, roc_auc_score, roc_curve,
    ConfusionMatrixDisplay, mean_squared_error, r2_score
)

# 1. Read dataset
df = pd.read_csv("diabetes.csv")
df.columns = df.columns.str.strip()

target = "Outcome" if "Outcome" in df.columns else "diabetes"

print("Dataset Shape:", df.shape)
print(df.head())
print("\nMissing Values:\n", df.isnull().sum())

# 2. Preprocessing
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Replace impossible zero values in medical measurements
zero_cols = [
    "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI"
]
for col in zero_cols:
    if col in df.columns:
        df[col] = df[col].replace(0, np.nan)
        df[col] = df[col].fillna(df[col].median())

# 3. Boxplot for outlier identification
plt.figure(figsize=(12, 5))
sns.boxplot(data=df.select_dtypes(include=np.number))
plt.xticks(rotation=45)
plt.title("Outlier Detection using Boxplots")
plt.tight_layout()
plt.show()

# 4. Correlation heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# 5. Separate features and target
X = df.drop(columns=[target])
y = df[target].astype(int)

# 6. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 7. Feature scaling for KNN
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 8. KNN with GridSearchCV to improve performance
params = {"n_neighbors": range(3, 22, 2)}
grid = GridSearchCV(
    KNeighborsClassifier(),
    params,
    cv=5,
    scoring="accuracy",
    n_jobs=-1
)
grid.fit(X_train_scaled, y_train)

knn = grid.best_estimator_
knn_pred = knn.predict(X_test_scaled)
knn_prob = knn.predict_proba(X_test_scaled)[:, 1]

print("\nBest KNN Parameters:", grid.best_params_)

# 9. Random Forest classifier
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
rf_prob = rf.predict_proba(X_test)[:, 1]

# 10. Evaluation function
def evaluate(name, actual, predicted, probabilities):
    print(f"\n--- {name} ---")
    print("Confusion Matrix:\n", confusion_matrix(actual, predicted))
    print("Accuracy:", round(accuracy_score(actual, predicted), 4))
    print("Error Rate:", round(1 - accuracy_score(actual, predicted), 4))
    print("Precision:", round(precision_score(actual, predicted, zero_division=0), 4))
    print("Recall:", round(recall_score(actual, predicted, zero_division=0), 4))
    print("ROC-AUC:", round(roc_auc_score(actual, probabilities), 4))
    print("MSE:", round(mean_squared_error(actual, predicted), 4))
    print("R2 Score:", round(r2_score(actual, predicted), 4))

evaluate("K-Nearest Neighbors", y_test, knn_pred, knn_prob)
evaluate("Random Forest", y_test, rf_pred, rf_prob)

# 11. Confusion matrices
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

ConfusionMatrixDisplay.from_predictions(
    y_test, knn_pred, display_labels=["No Diabetes", "Diabetes"],
    cmap="Blues", ax=axes[0]
)
axes[0].set_title("KNN Confusion Matrix")

ConfusionMatrixDisplay.from_predictions(
    y_test, rf_pred, display_labels=["No Diabetes", "Diabetes"],
    cmap="Greens", ax=axes[1]
)
axes[1].set_title("Random Forest Confusion Matrix")

plt.tight_layout()
plt.show()

# 12. ROC curves
for name, probabilities in [
    ("KNN", knn_prob), ("Random Forest", rf_prob)
]:
    fpr, tpr, _ = roc_curve(y_test, probabilities)
    plt.plot(
        fpr, tpr,
        label=f"{name} (AUC={roc_auc_score(y_test, probabilities):.3f})"
    )

plt.plot([0, 1], [0, 1], "k--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve Comparison")
plt.legend()
plt.show()

# 13. Compare model accuracy
results = pd.DataFrame({
    "Model": ["KNN", "Random Forest"],
    "Accuracy": [
        accuracy_score(y_test, knn_pred),
        accuracy_score(y_test, rf_pred)
    ],
    "Precision": [
        precision_score(y_test, knn_pred, zero_division=0),
        precision_score(y_test, rf_pred, zero_division=0)
    ],
    "Recall": [
        recall_score(y_test, knn_pred, zero_division=0),
        recall_score(y_test, rf_pred, zero_division=0)
    ],
    "ROC-AUC": [
        roc_auc_score(y_test, knn_prob),
        roc_auc_score(y_test, rf_prob)
    ]
})

print("\nModel Comparison:\n", results.round(4))
