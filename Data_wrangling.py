import pandas as pd
import numpy as np

# -----------------------------------
# STEP 1: LOAD THE DATASET
# -----------------------------------

# Read CSV file
data = pd.read_csv(r"C:/Users/kavya/Desktop/vscode/task1/sales_data.csv")

print("Original Dataset:\n")
print(data)

# -----------------------------------
# STEP 2: DATA IMMERSION
# -----------------------------------

print("\nFirst 5 Rows:\n")
print(data.head())

print("\nDataset Information:\n")
print(data.info())

print("\nStatistical Summary:\n")
print(data.describe())

print("\nCheck Missing Values:\n")
print(data.isnull().sum())

# -----------------------------------
# STEP 3: DATA WRANGLING
# -----------------------------------

# Remove duplicate rows
data = data.drop_duplicates()

# Fill missing numeric values with mean
numeric_columns = data.select_dtypes(include=np.number).columns

for col in numeric_columns:
    data[col] = data[col].fillna(data[col].mean())

# Convert column names to uppercase
data.columns = data.columns.str.upper()

# Add new column TOTAL_VALUE
if 'SALES' in data.columns and 'QUANTITY' in data.columns:
    data['TOTAL_VALUE'] = data['SALES'] * data['QUANTITY']

# -----------------------------------
# STEP 4: DISPLAY CLEANED DATA
# -----------------------------------

print("\nCleaned Dataset:\n")
print(data)

# -----------------------------------
# STEP 5: SAVE CLEANED DATA
# -----------------------------------

data.to_csv("sales_data.csv", index=False)

print("\nCleaned data saved successfully as 'cleaned_sales_data.csv'")