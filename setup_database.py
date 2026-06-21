import sqlite3
import pandas as pd

# Load cleaned data
df = pd.read_csv('cleaned_sales_data.csv')

# Connect to SQLite database (creates if doesn't exist)
conn = sqlite3.connect('amazon_sales.db')
cursor = conn.cursor()

# Create sales table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        order_id INTEGER PRIMARY KEY,
        order_date TEXT,
        product_id TEXT,
        product_name TEXT,
        category TEXT,
        region TEXT,
        quantity INTEGER,
        unit_price REAL,
        fulfillment_channel TEXT,
        seller_id TEXT,
        profit_margin REAL,
        total_revenue REAL,
        profit REAL
    )
''')

# Insert data
df.to_sql('sales', conn, if_exists='replace', index=False)

# Verify the data
print("Database setup complete!")
print("Data preview:")
print(pd.read_sql('SELECT * FROM sales LIMIT 5', conn))

# Close connection
conn.close()
