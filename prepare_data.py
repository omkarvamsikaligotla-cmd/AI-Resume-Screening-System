
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

# Load cleaned dataset
df = pd.read_csv("datasets/cleaned_resume_dataset.csv")

# Separate input features and target
X = df.drop("shortlisted", axis=1)
y = df["shortlisted"].map({"No": 0, "Yes": 1})

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Convert education_level into numerical columns
preprocessor = ColumnTransformer(
    transformers=[
        ("education", OneHotEncoder(handle_unknown="ignore"),
         ["education_level"])
    ],
    remainder="passthrough"
)

# Fit on training data and transform both sets
X_train_encoded = preprocessor.fit_transform(X_train)
X_test_encoded = preprocessor.transform(X_test)

# Display results
print("Training data shape:", X_train_encoded.shape)
print("Testing data shape:", X_test_encoded.shape)

print("\nTraining target shape:", y_train.shape)
print("Testing target shape:", y_test.shape)

print("\nEncoded feature names:")
print(preprocessor.get_feature_names_out())

print("\nData preparation completed successfully!")
