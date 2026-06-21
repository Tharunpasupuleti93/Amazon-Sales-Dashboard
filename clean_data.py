import pandas as pd
import numpy as np
from openpyxl.styles import Alignment
from openpyxl.utils.dataframe import dataframe_to_rows

# Load raw data
df = pd.read_csv('raw_sales_data.csv')

# Calculate additional metrics
df['total_revenue'] = df['quantity'] * df['unit_price']
df['profit'] = df['total_revenue'] * df['profit_margin']

# Convert order_date to datetime and format as string for Excel
df['order_date'] = pd.to_datetime(df['order_date']).dt.strftime('%Y-%m-%d')

# Handle missing values (if any)
df = df.dropna()

# Save cleaned data
df.to_csv('cleaned_sales_data.csv', index=False)

print("Data cleaning completed successfully!")
print(f"Total records: {len(df)}")
print(f"Total revenue: ${df['total_revenue'].sum():.2f}")
print(f"Total profit: ${df['profit'].sum():.2f}")

# Also save to Excel for Power BI compatibility with proper dates
with pd.ExcelWriter('cleaned_sales_data.xlsx', engine='openpyxl') as writer:
    df.to_excel(writer, index=False, sheet_name='Sheet1')

