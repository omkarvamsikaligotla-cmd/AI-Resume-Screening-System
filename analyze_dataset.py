
import pandas as pd

df = pd.read_csv("datasets/cleaned_resume_dataset.csv")

# Check education categories
print("--- Education Levels ---")
print(df["education_level"].value_counts())

# Check target distribution
print("\n--- Shortlisting Distribution ---")
print(df["shortlisted"].value_counts())

# Check target percentages
print("\n--- Shortlisting Percentages ---")
print(df["shortlisted"].value_counts(normalize=True) * 100)

# Check unique target values
print("\n--- Target Labels ---")
print(df["shortlisted"].unique())

print("\n--- Numerical Feature Ranges ---")

print(df.describe())

print("\n--- Education Levels ---")
print(df["education_level"].unique())

print("\n--- Shortlisting Labels ---")
print(df["shortlisted"].unique())
