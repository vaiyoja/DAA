
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Load Dataset
df = pd.read_csv("emails.csv")

# 2. Prepare Data
X = df["text"]
y = df["spam"]

# 3. Convert Text into Numbers
cv = CountVectorizer()
X = cv.fit_transform(X)

# 4. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Train Model
model = MultinomialNB()
model.fit(X_train, y_train)

# 6. Prediction
pred = model.predict(X_test)

# 7. Evaluation
print("Accuracy:", accuracy_score(y_test, pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))

# 8. Test New Email
email = ["Congratulations! You won a free prize"]
email = cv.transform(email)

result = model.predict(email)
print("Email Classification:",
      "Spam" if result[0] == 1 else "Not Spam")
