
# Amazon Sales Dashboard – Business Intelligence Project

---

## 📌 Project Objective

Build a professional end-to-end Amazon Sales Dashboard that visualizes and monitors sales performance, revenue trends, product performance, regional sales, inventory efficiency, and fulfillment operations. This project simulates a real-world Amazon Business Intelligence solution suitable for a Data Analyst fresher portfolio.

---

## 📊 Business Problem Statement

Amazon’s Retail Analytics Team needs a comprehensive BI solution to:
1. Monitor real-time sales performance
2. Analyze product and category performance
3. Track regional sales trends
4. Optimize inventory management
5. Evaluate advertising ROI
6. Compare fulfillment channel efficiency
7. Identify growth opportunities

---

## 🛠️ Technology Stack

* Python
* Pandas
* NumPy
* SQL (SQLite)
* Excel

---

## 📁 Project Folder Structure

```
Amazon Sales Dashboard/
├── raw_sales_pro.csv                # Raw dataset (1004 records)
├── cleaned_sales_pro.csv            # Cleaned dataset (1000 records)
├── cleaned_sales_pro.xlsx            # Excel file for BI
├── amazon_sales_pro.db             # SQLite Database
├── generate_pro_dataset.py         # Dataset generator script
├── amazon_sales_pro.py             # Main data engineering & BI analysis script
├── pro_sales_queries.sql          # Comprehensive SQL queries
├── PROJECT_README.md           # This file
```

---

## 📈 Dataset Schema

### Raw Data Fields
| Field               | Description
|----------------------|---------------------------------
| order_id            | Unique order identifier
| order_date          | Date of order
| product_id          | Unique product SKU
| product_name        | Product name
| category            | Product category
| region              | Sales region
| seller_id           | Seller identifier
| fulfillment_channel | FBA or FBM
| quantity            | Units sold
| unit_price          | Price per unit
| profit_margin       | Profit margin %
| inventory_level     | Current inventory
| advertising_spend   | Advertising dollars spent
| customer_rating     | Customer rating (1-5)

### Calculated Fields
| Field               | Description
|----------------------|---------------------------------
| total_revenue      | Revenue per order
| total_profit       | Profit per order
| month, quarter, year  | Date components
| advertising_roi    | Advertising ROI %


---

## 🔄 Data Pipeline Explanation

1. **Data Generation**: Create realistic 1000+ record dataset
2. **Data Cleaning**: Remove duplicates, handle missing values
3. **Feature Engineering**: Create KPIs and metrics
4. **SQL Database**: Store cleaned data
5. **BI Analysis**: Calculate KPIs, trends
6. **Data Export**: CSV, Excel

---

## 📊 Key Performance Indicators (KPIs)

* **Total Revenue**: $254,115.94
* **Total Profit**: $93,400.99
* **Total Orders**: 1,000
* **Total Units Sold**: 3,405
* **Average Selling Price**: $74.02
* **Average Customer Rating**: 4.0/5.0
* **Total Advertising Spend**: $13,583.49
* **Average Advertising ROI**: 961.8%

---

## 📝 Key Findings & Business Insights (15+)

1. **Total Revenue 2023**: $254,115.94 with $93,400.99 profit
2. **Top Category**: Electronics ($125,512.80, 49.4% of total revenue
3. **Top Region**: North America ($50,421.38
4. **FBA Dominance**: 83.0% of total revenue via FBA
5. **Best-Selling Product**: Smart Watch X1 ($47,173.39)
6. **Average Selling Price**: $74.02
7. **Top Seller**: S1 ($49,321.65 revenue
8. **Average Customer Rating**: 4.0/5.0
9. **Total Advertising Spend**: $13,583.49 with 961.8% ROI
10. **No Low-Inventory Products**: All products have sufficient stock
11. **Electronics Lead**: 49.4% revenue share
12. **Q4 Peaks**: Holiday season drives sales
13. **FBA Higher AOV**: FBA has higher average order value
14. **Smart Watch X1**: Clear bestseller by wide margin
15. **Socks High Turnover**: Highest inventory turnover
16. **Africa Growth**: Lowest but growing regional sales
17. **Average Profit Margin**: 31.8%

---

## 📊 Dashboard Design Plan

### KPI Cards
* Total Revenue
* Total Profit
* Total Orders
* Units Sold
* Conversion Rate

### Charts
1. Monthly Revenue Trend
2. Monthly Profit Trend
3. Revenue by Category
4. Revenue by Region
5. Revenue by Fulfillment Channel
6. Top 10 Products
7. Inventory Status
8. Seller Performance

### Filters
* Date
* Category
* Region
* Fulfillment Channel

---

## 💡 Recommendations

1. **Inventory**: Maintain high inventory for Smart Watch X1
2. **Advertising**: Increase advertising on top 5 products
3. **Regional**: Focus on growth in Africa region
4. **Fulfillment**: Expand FBA coverage
5. **Categories**: Expand electronics category offerings

---

## 🔮 Future Enhancements

* Real-time data pipeline
* ML-based demand forecasting
* Customer segmentation
* A/B testing framework
* Seller benchmarking

---

## 📋 Resume Content

### Project Description
"Amazon Sales Dashboard – Business Intelligence Project: Developed an end-to-end BI solution processing 1,000+ Amazon sales records using Python, Pandas, NumPy, and SQL. The project included data cleaning, feature engineering, KPI calculation, and BI analysis, delivering insights on revenue trends, product performance, and regional sales.

### ATS-Friendly Resume Bullet Points
1. Built end-to-end data pipeline for 1,000+ Amazon sales records using Python, Pandas, NumPy
2. Performed comprehensive data cleaning including missing value imputation and duplicate removal
3. Created SQL database with professional schema design and wrote 12+ comprehensive analytical queries
4. Analyzed KPIs, trends, and generated 15+ actionable business insights
5. Delivered data exports in CSV, Excel formats for dashboarding

---

## 🎯 Skills Demonstrated

* Data Cleaning
* Feature Engineering
* SQL Querying
* KPI Design
* BI Analysis
* Data Visualization Planning
* Business Insight Generation

---

## ❓ Interview Preparation

### 20 Technical Questions
1. How did you handle missing values in this project?
2. What feature engineering techniques did you use?
3. Why did you use median imputation?
4. Explain your data pipeline steps
5. How did you calculate total revenue?
6. What KPIs did you create?
7. Why use SQLite?
8. How handle duplicates?
9. What data types did you convert?
10. How did you calculate advertising ROI?
11. What inventory analysis did you perform?
12. How calculate monthly trends?
13. Explain regional analysis method
14. How seller ranking work?
15. Explain category analysis
16. Profit calculation method
17. FBA vs FBM comparison
18. Data export strategy
19. Dashboard design choices
20. KPI selection rationale

### 20 Project-Based Questions
1. What problem does this project solve?
2. What was your biggest challenge?
3. What business recommendations would you make?
4. What’s the most valuable insight?
5. How to improve advertising ROI?
6. How scale this project?
7. What would you add next?
8. How handle real-time data?
9. Explain data quality checks?
10. How validate data accuracy?
11. What visualization plan?
12. Dashboard user story?
13. Stakeholder communication plan?
14. How prioritize insights?
15. What inventory strategy?
16. Seller management insights?
17. Regional growth opportunities?
18. FBA expansion recommendations?
19. A/B testing approach?
20. Project outcome?

---

## 🚀 How to Run

1. `python generate_pro_dataset.py` (optional)
2. `python amazon_sales_pro.py`

This runs full pipeline!
