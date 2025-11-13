# Crop Recommendation System - Offline Version
# Author: Shashank Malagi

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the dataset
data = pd.read_csv("data/crop_data.csv")

# 2. Split features and target
X = data.drop("label", axis=1)
y = data["label"]

# 3. Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate
y_pred = model.predict(X_test)
print("Model Accuracy:", round(accuracy_score(y_test, y_pred)*100, 2), "%")
print("\nClassification Report:\n", classification_report(y_test, y_pred, zero_division=0))

# 6. User Input
print("\nEnter soil and climate data below:")
N = int(input("Nitrogen: "))
P = int(input("Phosphorus: "))
K = int(input("Potassium: "))
temperature = float(input("Temperature (°C): "))
humidity = float(input("Humidity (%): "))
ph = float(input("pH value: "))
rainfall = float(input("Rainfall (mm): "))

# 7. Prediction
input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
prediction = model.predict(input_data)
print("\n✅ Recommended Crop:", prediction[0])
