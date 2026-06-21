
"""
Amazon Sales Dashboard - Auto-Generate Excel Dashboard
"""
import pandas as pd
from datetime import datetime

# ----------------------
# Step 1: Load Cleaned Data
# ----------------------
print("Loading cleaned sales data...")
df = pd.read_csv("cleaned_sales_pro.csv")

# ----------------------
# Step 2: Calculate KPIs
# ----------------------
print("Calculating KPIs...")
total_revenue = df['total_revenue'].sum()
total_profit = df['total_profit'].sum()
total_orders = df['order_id'].nunique()
total_units = df['quantity'].sum()
avg_selling_price = df['unit_price'].mean()
avg_rating = df['customer_rating'].mean()

# ----------------------
# Step 3: Create Excel File with Dashboard
# ----------------------
print("Creating Excel Dashboard...")

# Create a Pandas Excel writer object
with pd.ExcelWriter("Amazon_Sales_Dashboard.xlsx", engine='xlsxwriter') as writer:
    # ------------------
    # 1. Sales Data Sheet
    # ------------------
    df.to_excel(writer, sheet_name="Sales Data", index=False)
    print("Sales Data sheet added.")
    
    # ------------------
    # 2. Dashboard Sheet
    # ------------------
    # Create a DataFrame for the Dashboard KPIs
    dashboard_data = {
        "Metric": [
            "Total Revenue",
            "Total Profit",
            "Total Orders",
            "Total Units Sold",
            "Average Selling Price",
            "Average Customer Rating"
        ],
        "Value": [
            f"${total_revenue:,.2f}",
            f"${total_profit:,.2f}",
            f"{total_orders}",
            f"{total_units}",
            f"${avg_selling_price:.2f}",
            f"{avg_rating:.1f}/5"
        ]
    }
    dashboard_df = pd.DataFrame(dashboard_data)
    
    # Write KPIs to Dashboard sheet
    dashboard_df.to_excel(writer, sheet_name="Dashboard", index=False, startrow=2, startcol=2)
    
    # ------------------
    # 3. Summary Tables
    # ------------------
    # Revenue by Category
    category_revenue = df.groupby('category')['total_revenue'].sum().sort_values(ascending=False).reset_index()
    category_revenue.columns = ["Product Category", "Total Revenue ($)"]
    category_revenue.to_excel(writer, sheet_name="Summary Tables", index=False, startrow=2, startcol=2)
    
    # Revenue by Region
    region_revenue = df.groupby('region')['total_revenue'].sum().sort_values(ascending=False).reset_index()
    region_revenue.columns = ["Region", "Total Revenue ($)"]
    region_revenue.to_excel(writer, sheet_name="Summary Tables", index=False, startrow=2, startcol=10)
    
    # Top 10 Products
    top_products = df.groupby(['product_id', 'product_name', 'category'])['total_revenue'].sum().sort_values(ascending=False).head(10).reset_index()
    top_products.columns = ["Product ID", "Product Name", "Category", "Total Revenue ($)"]
    top_products.to_excel(writer, sheet_name="Summary Tables", index=False, startrow=20, startcol=2)
    
    print("Excel Dashboard created successfully!")
    print("File saved as: Amazon_Sales_Dashboard.xlsx")

print("\n✅ Dashboard is ready! Open Amazon_Sales_Dashboard.xlsx to view it!")
