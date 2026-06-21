
# Amazon Sales Analytics Dashboard

**End-to-End Data Analytics Project**

---

## 📊 Project Overview

This project demonstrates a complete data analytics pipeline for Amazon sales data, from data collection to visualization. It includes realistic e-commerce sales analysis using **Python, Pandas, NumPy, SQL, and Excel, and Power BI.

**Domain**: E-Commerce / Retail Sales  
**Tools**: Python, Pandas, NumPy, SQLite, Excel, Power BI  
**Difficulty**: Beginner to Intermediate  

---

## 📁 Project Structure

```
Amazon Sales Dashboard/
├── raw_sales_data.csv          # Raw dataset (703 records)
├── cleaned_sales_data.csv       # Cleaned dataset (695 records)
├── cleaned_sales_data.xlsx       # Cleaned data for Excel/Power BI
├── amazon_sales.db              # SQLite Database
├── generate_dataset.py          # Script to generate realistic dataset
├── analyze_sales.py            # Main data cleaning & analysis script
├── sales_queries.sql           # SQL queries for analysis
└── README.md                   # This file
```

---

## 🚀 Quick Start

### 1. Generate Dataset (Optional)
```bash
python generate_dataset.py
```

### 2. Run Analysis Pipeline
```bash
python analyze_sales.py
```

This will:
1. Load raw data
2. Clean and clean data (remove duplicates, handle missing values)
3. Engineer features
4. Perform EDA
5. Export to CSV, Excel, and SQLite

---

## 📈 Key Results

### Overall Metrics (2023)
- **Total Revenue**: $99,992.14
- **Total Profit**: $36,250.66
- **Total Orders**: 695
- **Total Quantity Sold**: 2,132

### Revenue by Category
1. Electronics: $46,274.84 (46.3%)
2. Home & Kitchen: $28,007.74 (28.0%)
3. Sports: $15,200.66 (15.2%)
4. Clothing: $10,508.90 (10.5%)

### Top 5 Best-Selling Products
1. Smart Watch (P002) - $14,603.62
2. Air Fryer (P012) - $11,823.44
3. Running Shoes (P016) - $9,002.26
4. Wireless Headphones (P001) - $8,691.54
5. Blender (P011) - $7,263.89

---

## 📊 Dashboard Plan

### Power BI/Excel Dashboard Components
1. **KPI Cards**: Total Revenue, Profit, Orders, Quantity
2. **Line Chart**: Monthly Revenue Trends
3. **Bar Chart**: Revenue by Region
4. **Column Chart**: Revenue by Category
5. **Donut Chart**: FBA vs FBM Revenue
6. **Slicers**: Date, Region, Category

---

## 📝 Business Insights

1. **Electronics Dominance**: Electronics accounts for nearly half of total revenue
2. **Top Product: Smart Watch is the clear leader
3. **FBA Preference**: 80.8% of revenue comes from FBA
4. **Geographic Spread**: Australia leads slightly, with all regions performing well ($17k-$23k

---

## 📋 Resume Bullet Points (For Your Resume)

**Amazon Sales Analytics Dashboard | Data Analytics Project | June 2026

- Developed end-to-end data pipeline processing 700+ Amazon sales records using Python, Pandas, NumPy
- Performed data cleaning, missing value handling, duplicate removal, and feature engineering
- Analyzed sales trends using SQL queries in SQLite, calculating total revenue ($100k and profit ($36k
- Built interactive dashboards in Excel/Power BI visualizing category-wise, region-wise, and monthly sales
- Derived business insights identifying top-selling products and highest-revenue categories
- Technology Stack: Python, Pandas, NumPy, SQLite, Excel, Power BI

---

## ❓ Interview Questions & Answers

### Q1: How did you handle missing values in your dataset?
**A:** I used median imputation for numeric missing values (`unit_price`) grouped by product to maintain category-specific medians, then dropped the small number of categorical missing records.

### Q2: What was your approach to feature engineering?
**A:** I calculated core business metrics like `total_revenue` and `profit`, then extracted date components (month, quarter, year) for time-series analysis.

### Q3: Which product category performed the best?
**A:** Electronics was top category, contributing ~46% of total revenue.

### Q4: Why did you choose SQLite as your database?
**A:** SQLite is file-based, easy to set up for small-to-medium projects, and perfect for learning and perfect for this project scale. It requires no server.

### Q5: What were your key business insights?
**A:** Electronics dominates sales are through FBA, Smart Watch is best-selling product, and all regions are performing consistently.

---

## 📚 Learnings
- Data cleaning pipeline building
- Exploratory Data Analysis (EDA)
- SQL query writing
- Data visualization planning

---

## Author
Your Name  
3rd Year CSE Student
