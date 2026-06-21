
"""
Amazon Sales Dataset Generator
Creates realistic sales data with 700 records
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# --- Define realistic product catalog ---
product_catalog = [
    # Electronics
    ("P001", "Wireless Headphones", "Electronics", 89.99, 0.30),
    ("P002", "Smart Watch", "Electronics", 179.99, 0.48),
    ("P003", "Bluetooth Speaker", "Electronics", 45.99, 0.32),
    ("P004", "Laptop Stand", "Electronics", 39.99, 0.38),
    ("P005", "Wireless Charger", "Electronics", 24.99, 0.25),
    ("P006", "Power Bank", "Electronics", 29.99, 0.27),
    ("P007", "Keyboard", "Electronics", 34.99, 0.31),
    ("P008", "Mouse", "Electronics", 19.99, 0.28),
    
    # Home & Kitchen
    ("P009", "Coffee Maker", "Home & Kitchen", 69.99, 0.40),
    ("P010", "Desk Lamp", "Home & Kitchen", 18.99, 0.33),
    ("P011", "Blender", "Home & Kitchen", 59.99, 0.42),
    ("P012", "Air Fryer", "Home & Kitchen", 119.99, 0.45),
    
    # Sports
    ("P013", "Yoga Mat", "Sports", 21.99, 0.24),
    ("P014", "Water Bottle", "Sports", 8.99, 0.20),
    ("P015", "Protein Powder", "Sports", 27.99, 0.29),
    ("P016", "Running Shoes", "Sports", 84.99, 0.35),
    
    # Clothing
    ("P017", "Cotton T-Shirt", "Clothing", 12.99, 0.18),
    ("P018", "Backpack", "Clothing", 37.99, 0.26),
    ("P019", "Jacket", "Clothing", 54.99, 0.37),
    ("P020", "Socks (Pack of 3)", "Clothing", 9.99, 0.15),
]

# Sellers
sellers = ["S1", "S2", "S3", "S4", "S5"]

# Regions
regions = ["North America", "Europe", "Asia", "South America", "Australia"]

# Fulfillment channels
fulfillment = ["FBA", "FBM", "FBA", "FBA", "FBA"]  # Bias towards FBA

# --- Generate data ---
n_records = 700
data = []

# Start date for orders
start_date = datetime(2023, 1, 1)

for order_id in range(1, n_records + 1):
    # Random order date
    days_offset = np.random.randint(0, 365)
    order_date = start_date + timedelta(days=days_offset)
    
    # Pick product
    product_idx = np.random.randint(0, len(product_catalog))
    product_id, product_name, category, unit_price, profit_margin = product_catalog[product_idx]
    
    # Add slight price variation
    unit_price_variation = unit_price * np.random.uniform(0.95, 1.05)
    
    # Quantity
    quantity = np.random.randint(1, 6)
    
    # Region
    region = regions[np.random.randint(0, len(regions))]
    
    # Seller
    seller = sellers[np.random.randint(0, len(sellers))]
    
    # Fulfillment
    fulfillment_channel = fulfillment[np.random.randint(0, len(fulfillment))]
    
    data.append([
        order_id,
        order_date.strftime("%Y-%m-%d"),
        product_id,
        product_name,
        category,
        region,
        seller,
        fulfillment_channel,
        quantity,
        round(unit_price_variation, 2),
        round(profit_margin, 2)
    ])

# Create DataFrame
columns = [
    "order_id", "order_date", "product_id", "product_name",
    "category", "region", "seller_id", "fulfillment_channel",
    "quantity", "unit_price", "profit_margin"
]
df = pd.DataFrame(data, columns=columns)

# Introduce a few missing values for realism
df.loc[np.random.choice(df.index, 8), "unit_price"] = np.nan
df.loc[np.random.choice(df.index, 5), "category"] = np.nan

# Add duplicates (3 records)
duplicates = df.sample(3, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Save
df.to_csv("raw_sales_data.csv", index=False)
print(f"Generated realistic dataset with {len(df)} records")
print(f"Saved as raw_sales_data.csv")
