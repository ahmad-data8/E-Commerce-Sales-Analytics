import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Seed for reproducibility
np.random.seed(42)

# 1. Generate Fake Data
n_rows = 500

products = {
    'Laptop': (1200, 'Electronics'),
    'Smartphone': (800, 'Electronics'),
    'Headphones': (150, 'Electronics'),
    'T-Shirt': (25, 'Clothing'),
    'Jeans': (50, 'Clothing'),
    'Running Shoes': (100, 'Clothing'),
    'Coffee Maker': (80, 'Home Appliances'),
    'Blender': (60, 'Home Appliances')
}

product_names = list(products.keys())

data = {
    'Order_ID': [1000 + i for i in range(n_rows)],
    'Customer_ID': [random.randint(5000, 5200) for _ in range(n_rows)],
    'Product': [random.choice(product_names) for _ in range(n_rows)],
    'Quantity': [random.randint(1, 4) for _ in range(n_rows)],
    'Order_Date': [(datetime(2025, 1, 1) + timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(n_rows)],
    'Location': [random.choice(['Lahore', 'Karachi', 'Islamabad', 'Sargodha', 'Faisalabad']) for _ in range(n_rows)]
}

df = pd.DataFrame(data)

# Add Price, Category and Total Sales
df['Price'] = df['Product'].map(lambda x: products[x][0])
df['Category'] = df['Product'].map(lambda x: products[x][1])
df['Total_Sales'] = df['Quantity'] * df['Price']

# Introduce some missing values on purpose (for cleaning practice later)
for _ in range(15):
    df.loc[random.randint(0, n_rows-1), 'Location'] = np.nan

# 2. Save to CSV
df.to_csv('ecommerce_sales_data.csv', index=False)
print("Success: 'ecommerce_sales_data.csv' file has been successfully generated.")