
import pandas as pd

# Load dataset
df = pd.read_csv("datasets/ai_resume_screening.csv")

print("Original dataset shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

print("After removing duplicates:", df.shape)

# Display missing values
print("\nMissing values:")
print(df.isnull().sum())

# Display data types
print("\nData types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("datasets/cleaned_resume_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")
