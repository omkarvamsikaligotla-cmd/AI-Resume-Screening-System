import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("datasets/cleaned_resume_dataset.csv")

# Separate features and target
X = df.drop("shortlisted", axis=1)
y = df["shortlisted"].map({"No": 0, "Yes": 1})

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("education", OneHotEncoder(handle_unknown="ignore"),
         ["education_level"])
    ],
    remainder="passthrough"
)

# Create ML pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# Train model
print("Training Random Forest Model...")
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
print("\n--- Model Accuracy ---")
print(accuracy_score(y_test, y_pred))

print("\n--- Classification Report ---")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Not Shortlisted", "Shortlisted"]
))

print("\n--- Confusion Matrix ---")
print(confusion_matrix(y_test, y_pred))

print("\nModel training completed successfully!")
# Save trained model
joblib.dump(model, "resume_screening_model.pkl")

print("\nModel saved successfully!")