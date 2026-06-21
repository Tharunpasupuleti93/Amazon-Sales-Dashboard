
-- Amazon Sales Analytics - SQL Queries
-- Database: amazon_sales.db
-- Table: sales

-- ------------------------------------------------------
-- Query 1: Overall Revenue & Profit Summary
-- ------------------------------------------------------
SELECT 
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_quantity_sold,
    SUM(total_revenue) AS total_revenue,
    SUM(profit) AS total_profit
FROM sales;

-- ------------------------------------------------------
-- Query 2: Revenue by Product Category
-- ------------------------------------------------------
SELECT 
    category,
    SUM(total_revenue) AS category_revenue,
    SUM(profit) AS category_profit,
    COUNT(order_id) AS total_orders
FROM sales
GROUP BY category
ORDER BY category_revenue DESC;

-- ------------------------------------------------------
-- Query 3: Revenue by Region
-- ------------------------------------------------------
SELECT 
    region,
    SUM(total_revenue) AS region_revenue,
    SUM(profit) AS region_profit,
    COUNT(order_id) AS total_orders
FROM sales
GROUP BY region
ORDER BY region_revenue DESC;

-- ------------------------------------------------------
-- Query 4: Top 5 Best-Selling Products by Revenue
-- ------------------------------------------------------
SELECT 
    product_id,
    product_name,
    category,
    SUM(total_revenue) AS product_revenue,
    SUM(quantity) AS total_units_sold
FROM sales
GROUP BY product_id, product_name, category
ORDER BY product_revenue DESC
LIMIT 5;

-- ------------------------------------------------------
-- Query 5: Monthly Revenue Trends
-- ------------------------------------------------------
SELECT 
    year,
    month,
    month_name,
    SUM(total_revenue) AS monthly_revenue,
    SUM(profit) AS monthly_profit,
    COUNT(order_id) AS monthly_orders
FROM sales
GROUP BY year, month, month_name
ORDER BY year, month;

-- ------------------------------------------------------
-- Query 6: Fulfillment Channel (FBA vs FBM) Comparison
-- ------------------------------------------------------
SELECT 
    fulfillment_channel,
    SUM(total_revenue) AS channel_revenue,
    SUM(profit) AS channel_profit,
    COUNT(order_id) AS channel_orders,
    ROUND((SUM(total_revenue) / (SELECT SUM(total_revenue) FROM sales)) * 100, 2) AS revenue_percentage
FROM sales
GROUP BY fulfillment_channel
ORDER BY channel_revenue DESC;

-- ------------------------------------------------------
-- Query 7: Performance by Seller
-- ------------------------------------------------------
SELECT 
    seller_id,
    SUM(total_revenue) AS seller_revenue,
    SUM(profit) AS seller_profit,
    COUNT(order_id) AS seller_orders
FROM sales
GROUP BY seller_id
ORDER BY seller_revenue DESC;

-- ------------------------------------------------------
-- Query 8: Quarterly Performance Overview
-- ------------------------------------------------------
SELECT 
    year,
    quarter,
    SUM(total_revenue) AS quarterly_revenue,
    SUM(profit) AS quarterly_profit,
    COUNT(order_id) AS quarterly_orders
FROM sales
GROUP BY year, quarter
ORDER BY year, quarter;

-- ------------------------------------------------------
-- Query 9: Top 5 Most Profitable Products
-- ------------------------------------------------------
SELECT 
    product_id,
    product_name,
    category,
    SUM(profit) AS product_profit,
    AVG(profit_margin) AS avg_profit_margin
FROM sales
GROUP BY product_id, product_name, category
ORDER BY product_profit DESC
LIMIT 5;
