

import pandas as pd

file_path = "datasets/ai_resume_screening.csv"

df = pd.read_csv(file_path)

# 1. Dataset information
print("\n--- Dataset Information ---")
df.info()

# 2. Statistical summary
print("\n--- Statistical Summary ---")
print(df.describe(include="all"))

# 3. Duplicate records
print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

# 4. Missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# 5. Column names
print("\n--- Dataset Columns ---")
print(df.columns.tolist())

print("\n--- Shortlisting Distribution ---")

if "shortlisted" in df.columns:
    print(df["shortlisted"].value_counts())

    print("\nPercentage Distribution:")
    print(df["shortlisted"].value_counts(normalize=True) * 100)

else:
    print("The shortlisted column was not found.")
    print("Available columns:", df.columns.tolist())
