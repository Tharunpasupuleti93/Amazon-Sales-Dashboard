
"""
Amazon Sales Professional Dataset Generator
Creates realistic sales data with 1000+ records
Including inventory, advertising, and customer rating
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed
np.random.seed(42)

# --- Product Catalog ---
product_catalog = [
    ("P001", "Wireless Headphones Pro", "Electronics", 129.99, 0.32, 450),
    ("P002", "Smart Watch X1", "Electronics", 249.99, 0.48, 200),
    ("P003", "Bluetooth Speaker Max", "Electronics", 69.99, 0.30, 600),
    ("P004", "Ergonomic Laptop Stand", "Electronics", 49.99, 0.35, 800),
    ("P005", "Wireless Charger Duo", "Electronics", 39.99, 0.28, 750),
    ("P006", "Power Bank 20000mAh", "Electronics", 44.99, 0.26, 900),
    ("P007", "Mechanical Keyboard RGB", "Electronics", 79.99, 0.33, 350),
    ("P008", "Wireless Gaming Mouse", "Electronics", 49.99, 0.31, 400),
    ("P009", "Smart Coffee Maker", "Home & Kitchen", 99.99, 0.40, 280),
    ("P010", "LED Desk Lamp", "Home & Kitchen", 29.99, 0.32, 1200),
    ("P011", "High-Speed Blender", "Home & Kitchen", 89.99, 0.42, 320),
    ("P012", "Air Fryer XL", "Home & Kitchen", 149.99, 0.45, 200),
    ("P013", "Premium Yoga Mat", "Sports", 34.99, 0.28, 1500),
    ("P014", "Insulated Water Bottle", "Sports", 14.99, 0.22, 2000),
    ("P015", "Whey Protein 5lb", "Sports", 49.99, 0.29, 450),
    ("P016", "Running Shoes Elite", "Sports", 119.99, 0.36, 180),
    ("P017", "Organic Cotton T-Shirt", "Clothing", 19.99, 0.20, 2500),
    ("P018", "Travel Backpack Pro", "Clothing", 59.99, 0.27, 500),
    ("P019", "Winter Jacket", "Clothing", 99.99, 0.38, 250),
    ("P020", "Socks (6-Pack)", "Clothing", 14.99, 0.18, 3000),
]

sellers = ["S1", "S2", "S3", "S4", "S5", "S6"]
regions = ["North America", "Europe", "Asia", "South America", "Australia", "Africa"]
fulfillment = ["FBA", "FBA", "FBA", "FBA", "FBM", "FBA"]

# --- Generate Data ---
n_records = 1000
data = []
start_date = datetime(2023, 1, 1)

for order_id in range(1, n_records + 1):
    days_offset = np.random.randint(0, 365)
    order_date = start_date + timedelta(days=days_offset)
    
    product_idx = np.random.randint(0, len(product_catalog))
    product_id, product_name, category, unit_price, profit_margin, base_inventory = product_catalog[product_idx]
    
    unit_price_variation = unit_price * np.random.uniform(0.92, 1.08)
    quantity = np.random.randint(1, 7)
    
    region = regions[np.random.randint(0, len(regions))]
    seller = sellers[np.random.randint(0, len(sellers))]
    fulfillment_channel = fulfillment[np.random.randint(0, len(fulfillment))]
    
    # Inventory level (some variation)
    inventory_level = base_inventory - np.random.randint(0, int(base_inventory * 0.4))
    
    # Advertising spend
    advertising_spend = round(np.random.uniform(2.5, 25.0), 2)
    
    # Customer rating (1-5)
    customer_rating = np.random.randint(3, 6) + np.random.uniform(-0.3, 0.5)
    customer_rating = round(max(1, min(5, customer_rating)), 1)
    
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
        round(profit_margin, 2),
        max(0, inventory_level),
        advertising_spend,
        customer_rating
    ])

columns = [
    "order_id", "order_date", "product_id", "product_name",
    "category", "region", "seller_id", "fulfillment_channel",
    "quantity", "unit_price", "profit_margin",
    "inventory_level", "advertising_spend", "customer_rating"
]
df = pd.DataFrame(data, columns=columns)

# Add missing values
df.loc[np.random.choice(df.index, 12), "unit_price"] = np.nan
df.loc[np.random.choice(df.index, 8), "category"] = np.nan
df.loc[np.random.choice(df.index, 6), "customer_rating"] = np.nan

# Add duplicates
duplicates = df.sample(4, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Save
df.to_csv("raw_sales_pro.csv", index=False)
print(f"Generated enhanced dataset with {len(df)} records")
print("Saved as raw_sales_pro.csv")
