import pandas as pd

# 1. Load the generated dataset
df = pd.read_csv('ecommerce_sales_data.csv')

# 2. Display basic information about the data
print("--- Data Overview ---")
print(df.info())

# 3. Check for missing values in each column
print("\n--- Missing Values Count Before Cleaning ---")
print(df.isnull().sum())

# 4. Clean the Data: Fill missing values in 'Location' with 'Unknown'
df['Location'] = df['Location'].fillna('Unknown')

# 5. Verify if missing values are fixed
print("\n--- Missing Values Count After Cleaning ---")
print(df.isnull().sum())

# 6. Display the first 5 rows of the cleaned data
print("\n--- First 5 Rows of Cleaned Data ---")
print(df.head())