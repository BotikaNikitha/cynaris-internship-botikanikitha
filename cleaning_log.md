# BuildRight Construction – Data Cleaning Log

## Week 2 – Day 4

### 1. Dataset
- Dataset: BuildRight Construction
- Original format: Excel
- Cleaned format: CSV

### 2. Cleaning Operations

1. Checked missing values using isnull().sum().
2. Removed duplicate records using drop_duplicates().
3. Filled numeric missing values using median imputation.
4. Filled categorical missing values using mode imputation.
5. Detected outliers using the IQR method.
6. Standardised text values by removing whitespace and converting to lowercase.
7. Converted date columns into datetime format.
8. Standardised column names using lowercase and underscores.

### 3. Outlier Handling
Outliers were identified using the IQR method.
Genuine project values were preserved during detection.

### 4. Export
Cleaned dataset exported as clean_data.csv.

### 5. Tools Used
Python, Pandas, NumPy, VS Code.

### 6. Conclusion
The cleaning process improved dataset consistency and prepared the data for further analysis.