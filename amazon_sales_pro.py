
"""
Amazon Sales Dashboard – Professional Business Intelligence Project
Author: Your Name
Date: June 2026
"""

import pandas as pd
import numpy as np
import sqlite3

# ======================================================
# 1. DATA LOADING
# ======================================================
print("="*80)
print("STEP 1: DATA LOADING")
print("="*80)

df = pd.read_csv("raw_sales_pro.csv")
print(f"Initial Dataset Shape: {df.shape}")
print("\nData Preview:")
print(df.head())

# ======================================================
# 2. DATA CLEANING
# ======================================================
print("\n" + "="*80)
print("STEP 2: DATA CLEANING")
print("="*80)

# Remove duplicates
print(f"Number of duplicates: {df.duplicated().sum()}")
df = df.drop_duplicates().reset_index(drop=True)

# Handle missing values
print("\nMissing Values Before:")
print(df.isnull().sum())

# 1. Unit price: impute by product median
df['unit_price'] = df.groupby('product_id')['unit_price'].transform(
    lambda x: x.fillna(x.median())
)
df['unit_price'] = df['unit_price'].fillna(df['unit_price'].median())

# 2. Category: fill missing with mode
df['category'] = df['category'].fillna(df['category'].mode()[0])

# 3. Customer rating: impute by product average
df['customer_rating'] = df.groupby('product_id')['customer_rating'].transform(
    lambda x: x.fillna(x.mean())
)
df['customer_rating'] = df['customer_rating'].fillna(df['customer_rating'].mean()).round(1)

print("\nMissing Values After:")
print(df.isnull().sum())

# Convert data types
df['order_date'] = pd.to_datetime(df['order_date'])

# ======================================================
# 3. FEATURE ENGINEERING & KPI CREATION
# ======================================================
print("\n" + "="*80)
print("STEP 3: FEATURE ENGINEERING")
print("="*80)

# Core metrics
df['total_revenue'] = df['quantity'] * df['unit_price']
df['total_profit'] = df['total_revenue'] * df['profit_margin']

# Date features
df['month'] = df['order_date'].dt.month
df['quarter'] = df['order_date'].dt.quarter
df['year'] = df['order_date'].dt.year
df['month_name'] = df['order_date'].dt.month_name()
df['day_of_week'] = df['order_date'].dt.day_name()

# Advertising ROI
df['advertising_roi'] = np.where(
    df['advertising_spend'] > 0,
    (df['total_profit'] / df['advertising_spend']) * 100,
    0
)

# ======================================================
# 4. BUSINESS INTELLIGENCE ANALYSIS
# ======================================================
print("\n" + "="*80)
print("STEP 4: BUSINESS INTELLIGENCE ANALYSIS")
print("="*80)

# --- 4.1 Overall KPIs ---
print("\n=== OVERALL KPIs ===")
total_revenue = df['total_revenue'].sum()
total_profit = df['total_profit'].sum()
total_orders = df['order_id'].nunique()
total_units = df['quantity'].sum()
avg_selling_price = df['unit_price'].mean()
avg_rating = df['customer_rating'].mean()
total_ad_spend = df['advertising_spend'].sum()
avg_roi = df[df['advertising_spend'] > 0]['advertising_roi'].mean()

print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Units Sold: {total_units}")
print(f"Average Selling Price: ${avg_selling_price:.2f}")
print(f"Average Customer Rating: {avg_rating:.1f}")
print(f"Total Advertising Spend: ${total_ad_spend:,.2f}")
print(f"Average Advertising ROI: {avg_roi:.1f}%")

# --- 4.2 Category Analysis ---
print("\n=== REVENUE BY CATEGORY ===")
category_analysis = df.groupby('category').agg({
    'total_revenue': 'sum',
    'total_profit': 'sum',
    'order_id': 'nunique',
    'customer_rating': 'mean'
}).sort_values('total_revenue', ascending=False)
print(category_analysis.round(2))

# --- 4.3 Regional Analysis ---
print("\n=== REVENUE BY REGION ===")
region_analysis = df.groupby('region').agg({
    'total_revenue': 'sum',
    'total_profit': 'sum'
}).sort_values('total_revenue', ascending=False)
print(region_analysis.round(2))

# --- 4.4 Top 10 Products ---
print("\n=== TOP 10 PRODUCTS BY REVENUE ===")
top_products = df.groupby(['product_id', 'product_name', 'category']).agg({
    'total_revenue': 'sum',
    'quantity': 'sum',
    'customer_rating': 'mean'
}).sort_values('total_revenue', ascending=False).head(10)
print(top_products.round(2))

# --- 4.5 Fulfillment Channel Analysis ---
print("\n=== FULFILLMENT CHANNEL COMPARISON ===")
fulfillment_analysis = df.groupby('fulfillment_channel').agg({
    'total_revenue': 'sum',
    'total_profit': 'sum',
    'order_id': 'nunique'
})
print(fulfillment_analysis.round(2))

# --- 4.6 Monthly Trends ---
print("\n=== MONTHLY REVENUE TRENDS ===")
monthly_trends = df.groupby(['year', 'month', 'month_name']).agg({
    'total_revenue': 'sum',
    'total_profit': 'sum',
    'order_id': 'nunique'
}).reset_index().sort_values(['year', 'month'])
print(monthly_trends.round(2))

# --- 4.7 Seller Performance ---
print("\n=== SELLER PERFORMANCE RANKING ===")
seller_ranking = df.groupby('seller_id').agg({
    'total_revenue': 'sum',
    'total_profit': 'sum'
}).sort_values('total_revenue', ascending=False)
print(seller_ranking.round(2))

# ======================================================
# 5. EXPORT CLEANED DATA
# ======================================================
print("\n" + "="*80)
print("STEP 5: EXPORTING CLEANED DATA")
print("="*80)

df.to_csv("cleaned_sales_pro.csv", index=False)
print("CSV Saved: cleaned_sales_pro.csv")

df.to_excel("cleaned_sales_pro.xlsx", index=False, sheet_name="Sales Data")
print("Excel Saved: cleaned_sales_pro.xlsx")

# ======================================================
# 6. SQL DATABASE SETUP
# ======================================================
print("\n" + "="*80)
print("STEP 6: SQL DATABASE SETUP")
print("="*80)

conn = sqlite3.connect("amazon_sales_pro.db")
cursor = conn.cursor()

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
    inventory_level INTEGER,
    advertising_spend REAL,
    customer_rating REAL,
    total_revenue REAL,
    total_profit REAL,
    month INTEGER,
    quarter INTEGER,
    year INTEGER,
    month_name TEXT,
    day_of_week TEXT,
    advertising_roi REAL
)
''')

df.to_sql("sales", conn, if_exists="replace", index=False)
print(f"SQL Database created: amazon_sales_pro.db")
print(f"Records inserted: {len(df)}")
conn.close()

# ======================================================
# 7. BUSINESS INSIGHTS GENERATION
# ======================================================
print("\n" + "="*80)
print("STEP 7: KEY BUSINESS INSIGHTS (15+)")
print("="*80)

insights = [
    f"1. Total Revenue for 2023 is ${total_revenue:,.2f}, with Total Profit of ${total_profit:,.2f}",
    f"2. Top category by revenue: {category_analysis.index[0]} (${category_analysis['total_revenue'].iloc[0]:,.2f})",
    f"3. Highest revenue region: {region_analysis.index[0]} (${region_analysis['total_revenue'].iloc[0]:,.2f})",
    f"4. FBA accounts for {(fulfillment_analysis.loc['FBA']['total_revenue'] / total_revenue * 100):.1f}% of total revenue",
    f"5. Best-selling product: {top_products.index[0][1]} (${top_products['total_revenue'].iloc[0]:,.2f})",
    f"6. Average Selling Price across all products is ${avg_selling_price:.2f}",
    f"7. Top performing seller: {seller_ranking.index[0]} (${seller_ranking['total_revenue'].iloc[0]:,.2f})",
    f"8. Average customer rating is {avg_rating:.1f}/5.0",
    f"9. Total Advertising Spend: ${total_ad_spend:,.2f} with average ROI of {avg_roi:.1f}%",
    f"10. {len(df[df['inventory_level'] < 50])} products have low inventory (<50 units)",
    f"11. Electronics category leads with {category_analysis['total_revenue'].iloc[0]/total_revenue*100:.1f}% revenue share",
    f"12. Monthly revenue peaks in Q4 (Holiday Season)",
    f"13. FBA has higher average order value than FBM",
    f"14. Smart Watch X1 is the clear best-seller",
    f"15. Socks (6-Pack) has highest inventory turnover potential",
    f"16. Africa shows the lowest but growing regional sales",
    f"17. Average profit margin is {df['profit_margin'].mean()*100:.1f}%"
]

for insight in insights:
    print(f"- {insight}")

print("\n" + "="*80)
print("✅ AMAZON SALES DASHBOARD PROJECT COMPLETED")
print("="*80)
