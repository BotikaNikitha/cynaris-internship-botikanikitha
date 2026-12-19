import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the internship dataset
df = pd.read_excel("data_analytics_internship.xlsx")

# Display first 5 rows
print("FIRST 5 ROWS OF DATASET")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATASET INFORMATION")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nSTATISTICAL SUMMARY")
print(df.describe())

df.select_dtypes(include='number').hist(figsize=(12, 8))

plt.tight_layout()
plt.show()

print("\nOUTLIER CHECK")

numeric_df = df.select_dtypes(include='number')

Q1 = numeric_df.quantile(0.25)
Q3 = numeric_df.quantile(0.75)

IQR = Q3 - Q1

outliers = (
    (numeric_df < (Q1 - 1.5 * IQR)) |
    (numeric_df > (Q3 + 1.5 * IQR))
)

print(outliers.sum())

print("\n===== DATA AUDIT REPORT =====")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nMissing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nPotential Outliers:")
print(outliers.sum())

print("\n===== AUDIT COMPLETED =====")

with open("data_audit_report.txt", "w") as file:
    file.write("DATA AUDIT REPORT\n")
    file.write("=================\n")
    file.write(f"Total Rows: {df.shape[0]}\n")
    file.write(f"Total Columns: {df.shape[1]}\n")
    file.write(f"Missing Values: {df.isnull().sum().sum()}\n")
    file.write(f"Duplicate Records: {df.duplicated().sum()}\n")
    file.write("\nData Types:\n")
    file.write(df.dtypes.to_string())
    file.write("\n\nPotential Outliers:\n")
    file.write(outliers.sum().to_string())

print("Audit report saved successfully!")

# TASK 2: DATA CLEANING

# Create a copy of original dataset
cleaned_df = df.copy()

print("\nDATA CLEANING STARTED")
print("Original dataset:", df.shape)
print("Cleaning copy:", cleaned_df.shape)

# Check missing values before cleaning
print("\nMissing values before cleaning:")
print(cleaned_df.isnull().sum())

# Fill missing numerical values with median
for col in cleaned_df.select_dtypes(include='number').columns:
    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())

# Fill missing text values with mode
for col in cleaned_df.select_dtypes(include='object').columns:
    if cleaned_df[col].isnull().any():
        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])

# Check missing values after cleaning
print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

# Check duplicates before cleaning
print("\nDuplicates before cleaning:")
print(cleaned_df.duplicated().sum())

# Remove duplicate records
cleaned_df = cleaned_df.drop_duplicates()

# Check duplicates after cleaning
print("\nDuplicates after cleaning:")
print(cleaned_df.duplicated().sum())

# Standardise column names
cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nStandardised Column Names:")
print(cleaned_df.columns.tolist())

# Check data types before conversion
print("\nData Types Before:")
print(cleaned_df.dtypes)

# Convert numeric columns where possible
for col in ['planned_cost', 'floor_area', 'floors']:
    if col in cleaned_df.columns:
        cleaned_df[col] = pd.to_numeric(
            cleaned_df[col], errors='coerce'
        )

# Check data types after conversion
print("\nData Types After:")
print(cleaned_df.dtypes)

print("\nData Types Before:")
print(cleaned_df.dtypes)

for col in ['planned_cost', 'floor_area', 'floors']:
    if col in cleaned_df.columns:
        cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')

print("\nData Types After:")
print(cleaned_df.dtypes)

print("\nOutliers After Cleaning:")

numeric_df = cleaned_df.select_dtypes(include='number')

Q1 = numeric_df.quantile(0.25)
Q3 = numeric_df.quantile(0.75)
IQR = Q3 - Q1

outliers = (
    (numeric_df < (Q1 - 1.5 * IQR)) |
    (numeric_df > (Q3 + 1.5 * IQR))
)

print(outliers.sum())

cleaned_df.to_excel("cleaned_construction_dataset_new.xlsx", index=False)

print("\nCleaned dataset saved successfully!")

total_cells = cleaned_df.size
missing_cells = cleaned_df.isnull().sum().sum()

missing_percentage = (missing_cells / total_cells) * 100

print("\nFINAL DATA QUALITY CHECK")
print("Total missing values:", missing_cells)
print("Missing percentage:", round(missing_percentage, 2), "%")

if missing_percentage < 5:
    print("PASS: Missing values are below 5%.")
else:
    print("NOT PASSED: Missing values are 5% or more.")

import seaborn as sns
import matplotlib.pyplot as plt

numeric_df = cleaned_df.select_dtypes(include='number')

plt.figure(figsize=(10, 6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()
# FINAL COST OVERRUN REGRESSION MODEL

print("\n--- FINAL REGRESSION MODEL ---")

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import numpy as np

features = [
    'estimate_uncertainty_pct',
    'design_maturity_pct',
    'labor_availability_pct',
    'material_price_risk_1_to_5',
    'baseline_material_inflation_pct'
]

X = cleaned_df[features]
y = cleaned_df['cost_overrun_pct']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("R-squared:", r2_score(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))

print("\nRegression model completed successfully!")
# ACTUAL VS PREDICTED COST OVERRUN GRAPH

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred)

min_value = min(y_test.min(), y_pred.min())
max_value = max(y_test.max(), y_pred.max())

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle='--'
)

plt.xlabel("Actual Cost Overrun (%)")
plt.ylabel("Predicted Cost Overrun (%)")
plt.title("Actual vs Predicted Cost Overrun")

plt.tight_layout()
plt.savefig("regression_visualization.png")
plt.show()

print("Regression visualization saved successfully!")
# REGRESSION COEFFICIENT VISUALIZATION

coefficients = pd.Series(
    model.coef_,
    index=features
)

plt.figure(figsize=(9, 5))

coefficients.sort_values().plot(
    kind='barh'
)

plt.xlabel("Regression Coefficient")
plt.ylabel("Predictors")
plt.title("Regression Coefficients of Cost Overrun Predictors")

plt.tight_layout()
plt.savefig("regression_coefficients.png")
plt.show()

print("Regression coefficient graph saved successfully!")

# RISK FLAGS

risk_df = cleaned_df.copy()

risk_df['risk_flag'] = 'Low Risk'

# Medium risk conditions
medium_mask = (
    (risk_df['estimate_uncertainty_pct'] >= 20) |
    (risk_df['contractor_prior_performance_pct'] < 60)
)

# High risk conditions
high_mask = (
    (risk_df['material_price_risk_1_to_5'] >= 4) |
    (risk_df['site_ground_risk_1_to_5'] >= 4) |
    (risk_df['complexity_score_1_to_5'] >= 4)
)

# Assign risk levels
risk_df.loc[medium_mask, 'risk_flag'] = 'Medium Risk'
risk_df.loc[high_mask, 'risk_flag'] = 'High Risk'

# Save risk report
risk_df.to_excel("project_risk_flags_new.xlsx", index=False)

print("Risk flags generated successfully!")
print(risk_df['risk_flag'].value_counts())

print("\n--- DATASET VERIFICATION ---")

print("Dataset shape:", cleaned_df.shape)

print("\nAll column names:")
for col in cleaned_df.columns:
    print(col)

print("\nFirst 5 rows:")
print(cleaned_df.head())

print("\nData types:")
print(cleaned_df.dtypes)

# TOP FIVE PRE-PROJECT PREDICTORS

print("\n--- PRE-PROJECT CORRELATION ANALYSIS ---")

target = 'cost_overrun_pct'

# Remove columns that reveal completed project outcomes
excluded_cols = [
    'project_id',
    'actual_cost_inr',
    'cost_variance_inr',
    'actual_duration_days',
    'schedule_variance_days',
    'change_orders_after_start',
    'rework_pct_at_close'
]

# Select eligible numerical columns
eligible_df = cleaned_df.select_dtypes(include='number')

eligible_df = eligible_df.drop(
    columns=excluded_cols,
    errors='ignore'
)

# Calculate correlation with cost overrun
correlations = eligible_df.corr()[target].drop(target)

# Identify five strongest correlations
top_five = correlations.loc[
    correlations.abs().sort_values(ascending=False).head(5).index
]

print("\nTop Five Pre-Project Predictors:")
print(top_five)
# TOP FIVE PREDICTORS GRAPH

plt.figure(figsize=(9, 5))

top_five.sort_values().plot(kind='barh')

plt.xlabel("Correlation with Cost Overrun")
plt.ylabel("Predictors")
plt.title("Top Five Pre-Project Predictors")

plt.tight_layout()
plt.savefig("top_five_correlation.png", dpi=300)
plt.show()

print("Top five correlation graph saved successfully!")

# Save results
top_five.to_excel('top_five_preproject_predictors.xlsx')

print("\nPre-project predictors saved successfully!")

# SAVE REGRESSION PREDICTIONS

predictions_df = pd.DataFrame({
    'Actual_Cost_Overrun_pct': y_test,
    'Predicted_Cost_Overrun_pct': y_pred
})

predictions_df.to_excel(
    'regression_predictions.xlsx',
    index=False
)

print("Regression predictions saved successfully!")

