import pandas as pd
import numpy as np

# Load original BuildRight dataset
df = pd.read_excel("buildright_construction_synthetic_training (1).xlsx")

print("BUILD RIGHT - WEEK 2 DAY 4")
print("DATA CLEANING PIPELINE")
print("------------------------------")

# Dataset information
print("\nOriginal Dataset Shape:", df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:", df.isnull().sum().sum())

# Duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Data types
print("\nData Types:")
print(df.dtypes)

# Create a copy for cleaning
cleaned_df = df.copy()

# Remove duplicate rows
cleaned_df = cleaned_df.drop_duplicates()

# Fill numeric missing values with median
numeric_columns = cleaned_df.select_dtypes(include=np.number).columns

for col in numeric_columns:
    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())

# Fill text missing values with mode
categorical_columns = cleaned_df.select_dtypes(include='object').columns

for col in categorical_columns:
    if cleaned_df[col].isnull().any():
        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])

print("\nAfter Missing Value Treatment:")
print("Missing Values:", cleaned_df.isnull().sum().sum())
print("Duplicate Records:", cleaned_df.duplicated().sum())

# Detect outliers using IQR method

print("\nOUTLIER DETECTION REPORT")
print("------------------------")

outlier_report = {}

for col in numeric_columns:
    if col == 'project_id':
        continue

    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = (
        (cleaned_df[col] < lower_limit) |
        (cleaned_df[col] > upper_limit)
    )

    outlier_report[col] = outliers.sum()

for col, count in outlier_report.items():
    if count > 0:
        print(f"{col}: {count} outliers")

print("\nOutlier detection completed.")

# Standardise text columns

text_columns = cleaned_df.select_dtypes(include='object').columns

for col in text_columns:
    cleaned_df[col] = cleaned_df[col].apply(
        lambda x: x.strip().lower() if isinstance(x, str) else x
    )

print("\nText Standardisation Completed.")

for col in text_columns:
    print(col, ":", cleaned_df[col].nunique(), "unique values")

# Convert date columns to datetime format

date_columns = [
    'planned_start_date',
    'planned_finish_date',
    'actual_finish_date'
]

for col in date_columns:
    cleaned_df[col] = pd.to_datetime(
        cleaned_df[col],
        errors='coerce'
    )

print("\nDate Type Conversion:")
for col in date_columns:
    print(col, ":", cleaned_df[col].dtype)

# Standardise column names

cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
)

print("\nStandardised Column Names:")
print(cleaned_df.columns.tolist())

# Export cleaned dataset

cleaned_df.to_csv("clean_data.csv", index=False)

print("\nCleaned dataset exported successfully!")
print("Final Dataset Shape:", cleaned_df.shape)
print("Final Missing Values:", cleaned_df.isnull().sum().sum())
print("Final Duplicate Records:", cleaned_df.duplicated().sum())

print("\nBEFORE AND AFTER DATA QUALITY COMPARISON")
print("----------------------------------------")

comparison = pd.DataFrame({
    "Metric": [
        "Rows",
        "Columns",
        "Missing Values",
        "Duplicate Records"
    ],
    "Before Cleaning": [
        df.shape[0],
        df.shape[1],
        df.isnull().sum().sum(),
        df.duplicated().sum()
    ],
    "After Cleaning": [
        cleaned_df.shape[0],
        cleaned_df.shape[1],
        cleaned_df.isnull().sum().sum(),
        cleaned_df.duplicated().sum()
    ]
})

print(comparison.to_string(index=False))
comparison.to_csv("cleaning_comparison.csv", index=False)
print("\nComparison saved as cleaning_comparison.csv")