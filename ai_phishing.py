import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("dataset.csv")

X = data.drop("label", axis=1)
y = data["label"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))

print("\n=== AI Phishing Detector ===")

url_length = int(input("Enter URL Length: "))
special_chars = int(input("Enter Number of Special Characters: "))
has_https = int(input("HTTPS? (1=Yes, 0=No): "))

result = model.predict([[url_length, special_chars, has_https]])

if result[0] == 1:
    print("\n⚠️ Phishing Website Detected")
else:
    print("\n✅ Legitimate Website")