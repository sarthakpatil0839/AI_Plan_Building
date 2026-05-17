import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Correct dataset path
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "house_data.csv")

print("Dataset path:", DATASET_PATH)

# Load dataset
data = pd.read_csv(DATASET_PATH)

X = data[['area', 'bedrooms', 'bathrooms']]
y = data[['bedroom_size', 'hall_size', 'kitchen_size']]

model = LinearRegression()
model.fit(X, y)

# Save model inside model folder
MODEL_PATH = os.path.join(os.path.dirname(__file__), "house_model.pkl")
joblib.dump(model, MODEL_PATH)

print("✅ Model trained and saved successfully")
