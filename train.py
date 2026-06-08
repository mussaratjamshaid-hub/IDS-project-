import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("dataset.csv")

# Features & target
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Encode categorical values
X = pd.get_dummies(X)

# Save column structure (VERY IMPORTANT)
model_columns = X.columns

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

# Save columns
pickle.dump(model_columns, open("columns.pkl", "wb"))

print("Model & columns saved successfully!")