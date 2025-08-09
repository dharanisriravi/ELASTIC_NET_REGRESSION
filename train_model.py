import pandas as pd
from sklearn.linear_model import ElasticNet
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pickle

# Load dataset
df = pd.read_csv("stress_dataset.csv")

# Features and target
X = df.drop("stress_score", axis=1)
y = df["stress_score"]

# Scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train Elastic Net model
model = ElasticNet(alpha=0.1, l1_ratio=0.5)
model.fit(X_train, y_train)

# Save model and scaler
with open("model/stress_model.pkl", "wb") as f:
    pickle.dump((model, scaler), f)

print("Model trained and saved successfully!")
