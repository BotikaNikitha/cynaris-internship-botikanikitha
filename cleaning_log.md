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

7. CIA AI Tutor – Time Series Missing Values

Key Learning

Time-series data must be cleaned while preserving chronological order.

Best strategies:

1. Linear Interpolation: Estimates missing values between known observations.
2. Time Interpolation: Considers actual time intervals between observations.
3. Forward Fill: Uses the previous known value for short gaps.
4. Seasonal Methods: Useful when data follows seasonal patterns.
5. Deletion: Can be considered when missing data is excessive and cannot be reliably estimated.

Important Points

- Never shuffle time-series observations before processing.
- Avoid blindly using global mean or median.
- Choose an imputation method based on the data pattern.
- Document the reason for selecting each method.

Conclusion

Time-aware interpolation is a useful starting method for many time-series datasets. The method should be selected based on trend, seasonality, and gap length.

Tools: Python, Pandas.