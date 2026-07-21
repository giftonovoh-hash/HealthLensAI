import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load the dataset
df = pd.read_csv("dataset.csv")

# Select features
X = df[["Age", "BMI"]]

# Target
y = df["Risk"]

# Train the model
model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# Save the model
joblib.dump(model, "model.pkl")

print("✅ AI model trained successfully!")