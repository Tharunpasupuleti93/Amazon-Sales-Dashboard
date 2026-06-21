
"""
Amazon Sales Analysis - Professional Data Cleaning & Feature Engineering
Author: Your Name
Date: June 2026
"""

import pandas as pd
import numpy as np
import sqlite3

# ------------------------------------------------------
# Step 1: Data Loading
# ------------------------------------------------------
print("="*50)
print("Step 1: Loading Data")
print("="*50)
df = pd.read_csv("raw_sales_data.csv")
print(f"Initial shape: {df.shape}")
print(f"\nFirst 5 rows:\n{df.head()}")

# ------------------------------------------------------
# Step 2: Data Cleaning
# ------------------------------------------------------
print("\n" + "="*50)
print("Step 2: Data Cleaning")
print("="*50)

# 2.1 Remove duplicates
print(f"Number of duplicates: {df.duplicated().sum()}")
df = df.drop_duplicates().reset_index(drop=True)
print(f"After removing duplicates: {df.shape}")

# 2.2 Handle missing values
print(f"\nMissing values before:\n{df.isnull().sum()}")

# Fill unit_price with median by product
df['unit_price'] = df.groupby('product_id')['unit_price'].transform(
    lambda x: x.fillna(x.median())
)

# Fill remaining missing unit_price with overall median
df['unit_price'] = df['unit_price'].fillna(df['unit_price'].median())

# Drop rows with missing category (only 5)
df = df.dropna(subset=['category']).reset_index(drop=True)
print(f"\nMissing values after:\n{df.isnull().sum()}")

# 2.3 Data Type Conversion
df['order_date'] = pd.to_datetime(df['order_date'])

# ------------------------------------------------------
# Step 3: Feature Engineering
# ------------------------------------------------------
print("\n" + "="*50)
print("Step 3: Feature Engineering")
print("="*50)

# Calculate core metrics
df['total_revenue'] = df['quantity'] * df['unit_price']
df['profit'] = df['total_revenue'] * df['profit_margin']

# Extract date components
df['month'] = df['order_date'].dt.month
df['quarter'] = df['order_date'].dt.quarter
df['year'] = df['order_date'].dt.year
df['month_name'] = df['order_date'].dt.month_name()

# ------------------------------------------------------
# Step 4: Exploratory Data Analysis (EDA)
# ------------------------------------------------------
print("\n" + "="*50)
print("Step 4: Exploratory Data Analysis")
print("="*50)

print("\n1. Overall Metrics:")
total_revenue = df['total_revenue'].sum()
total_profit = df['profit'].sum()
total_orders = df['order_id'].nunique()
total_quantity = df['quantity'].sum()
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Quantity Sold: {total_quantity}")

print("\n2. Revenue by Category:")
category_revenue = df.groupby('category')['total_revenue'].sum().sort_values(ascending=False)
print(category_revenue.round(2))

print("\n3. Revenue by Region:")
region_revenue = df.groupby('region')['total_revenue'].sum().sort_values(ascending=False)
print(region_revenue.round(2))

print("\n4. Top 5 Best-Selling Products:")
top_products = df.groupby(['product_id', 'product_name'])['total_revenue'].sum().sort_values(ascending=False).head(5)
print(top_products.round(2))

print("\n5. Fulfillment Channel Comparison:")
fulfillment_revenue = df.groupby('fulfillment_channel')['total_revenue'].sum()
print(fulfillment_revenue.round(2))

# ------------------------------------------------------
# Step 5: Export Cleaned Data
# ------------------------------------------------------
print("\n" + "="*50)
print("Step 5: Exporting Cleaned Data")
print("="*50)

# Export to CSV
df.to_csv("cleaned_sales_data.csv", index=False)
print("CSV file saved: cleaned_sales_data.csv")

# Export to Excel
df.to_excel("cleaned_sales_data.xlsx", index=False, sheet_name="Sales Data")
print("Excel file saved: cleaned_sales_data.xlsx")

# ------------------------------------------------------
# Step 6: Set up SQL Database
# ------------------------------------------------------
print("\n" + "="*50)
print("Step 6: Setting up SQL Database")
print("="*50)

# Connect to SQLite (creates DB if doesn't exist)
conn = sqlite3.connect("amazon_sales.db")
cursor = conn.cursor()

# Create table schema
cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT,
    product_id TEXT,
    product_name TEXT,
    category TEXT,
    region TEXT,
    seller_id TEXT,
    fulfillment_channel TEXT,
    quantity INTEGER,
    unit_price REAL,
    profit_margin REAL,
    total_revenue REAL,
    profit REAL,
    month INTEGER,
    quarter INTEGER,
    year INTEGER,
    month_name TEXT
)
''')

# Insert data
df.to_sql("sales", conn, if_exists="replace", index=False)

print("SQL Database created: amazon_sales.db")
print("Table name: sales")
print(f"Records inserted: {len(df)}")

conn.close()

print("\n" + "="*50)
print("✅ Data Pipeline Completed Successfully!")
print("="*50)
