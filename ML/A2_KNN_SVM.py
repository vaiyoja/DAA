# Email Spam Detection using KNN and SVM

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, classification_report,
    confusion_matrix, ConfusionMatrixDisplay
)

# 1. Load Dataset
df = pd.read_csv("emails.csv")

print("Dataset Shape:", df.shape)
print("\nMissing Values:", df.isnull().sum().sum())

# 2. Data Preprocessing
df.drop(columns=["Email No."], errors="ignore", inplace=True)
df.dropna(inplace=True)

X = df.drop(columns=["Prediction"])
y = df["Prediction"]

# 3. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Feature Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 5. KNN Classification
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
knn_pred = knn.predict(X_test)

# 6. SVM Classification
svm = SVC(kernel="linear", random_state=42)
svm.fit(X_train, y_train)
svm_pred = svm.predict(X_test)

# 7. Evaluate Models
print("\n--- KNN Results ---")
print("Accuracy:", round(accuracy_score(y_test, knn_pred), 4))
print(classification_report(y_test, knn_pred))

print("\n--- SVM Results ---")
print("Accuracy:", round(accuracy_score(y_test, svm_pred), 4))
print(classification_report(y_test, svm_pred))

# 8. Confusion Matrices
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

ConfusionMatrixDisplay.from_predictions(
    y_test, knn_pred,
    display_labels=["Not Spam", "Spam"],
    cmap="Blues", ax=axes[0]
)
axes[0].set_title("KNN Confusion Matrix")

ConfusionMatrixDisplay.from_predictions(
    y_test, svm_pred,
    display_labels=["Not Spam", "Spam"],
    cmap="Greens", ax=axes[1]
)
axes[1].set_title("SVM Confusion Matrix")

plt.tight_layout()
plt.show()

# 9. Compare Model Accuracy
results = pd.DataFrame({
    "Algorithm": ["KNN", "SVM"],
    "Accuracy": [
        accuracy_score(y_test, knn_pred),
        accuracy_score(y_test, svm_pred)
    ]
})

print("\n--- Model Comparison ---")
print(results)

sns.barplot(data=results, x="Algorithm", y="Accuracy")
plt.title("KNN vs SVM Accuracy")
plt.ylim(0, 1)
plt.show()