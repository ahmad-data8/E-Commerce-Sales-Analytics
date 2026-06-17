import pandas as pd

# 1. Load the cleaned data (We will use the same CSV since we filled missing values dynamically)
df = pd.read_csv('ecommerce_sales_data.csv')
df['Location'] = df['Location'].fillna('Unknown') # Ensuring data is clean

print("==================================================")
print("             E-COMMERCE BUSINESS INSIGHTS         ")
print("==================================================")

# Question 1: Total Revenue Generated
total_revenue = df['Total_Sales'].sum()
print(f"Total Revenue Generated: ${total_revenue:,.2f}\n")

# Question 2: Top 3 Best-Selling Products (by Quantity)
print("--- Top 3 Best-Selling Products ---")
top_products = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(3)
print(top_products.to_string())
print("\n")

# Question 3: Total Sales Revenue by Location (City)
print("--- Sales Revenue by Location ---")
location_sales = df.groupby('Location')['Total_Sales'].sum().sort_values(ascending=False)
print(location_sales.to_string())
print("\n")

# Question 4: Revenue Share by Category
print("--- Revenue Share by Product Category ---")
category_sales = df.groupby('Category')['Total_Sales'].sum().sort_values(ascending=False)
print(category_sales.to_string())
print("==================================================")