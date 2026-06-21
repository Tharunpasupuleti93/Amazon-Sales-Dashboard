
-- ======================================================
-- AMAZON SALES DASHBOARD - PROFESSIONAL SQL QUERIES
-- Database: amazon_sales_pro.db
-- Table: sales
-- ======================================================

-- ------------------------------------------------------
-- Query 1: Overall KPI Summary
-- ------------------------------------------------------
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    SUM(total_revenue) AS total_revenue,
    SUM(total_profit) AS total_profit,
    AVG(unit_price) AS avg_selling_price,
    AVG(customer_rating) AS avg_customer_rating,
    SUM(advertising_spend) AS total_ad_spend,
    AVG(CASE WHEN advertising_spend > 0 THEN advertising_roi ELSE NULL END) AS avg_ad_roi
FROM sales;

-- ------------------------------------------------------
-- Query 2: Revenue by Category
-- ------------------------------------------------------
SELECT
    category,
    SUM(total_revenue) AS category_revenue,
    SUM(total_profit) AS category_profit,
    COUNT(order_id) AS category_orders,
    AVG(customer_rating) AS avg_category_rating
FROM sales
GROUP BY category
ORDER BY category_revenue DESC;

-- ------------------------------------------------------
-- Query 3: Revenue by Region
-- ------------------------------------------------------
SELECT
    region,
    SUM(total_revenue) AS region_revenue,
    SUM(total_profit) AS region_profit,
    COUNT(order_id) AS region_orders
FROM sales
GROUP BY region
ORDER BY region_revenue DESC;

-- ------------------------------------------------------
-- Query 4: Top 10 Products
-- ------------------------------------------------------
SELECT
    product_id,
    product_name,
    category,
    SUM(total_revenue) AS product_revenue,
    SUM(quantity) AS product_units_sold,
    AVG(customer_rating) AS avg_product_rating,
    SUM(advertising_spend) AS product_ad_spend
FROM sales
GROUP BY product_id, product_name, category
ORDER BY product_revenue DESC
LIMIT 10;

-- ------------------------------------------------------
-- Query 5: Fulfillment Channel Performance
-- ------------------------------------------------------
SELECT
    fulfillment_channel,
    SUM(total_revenue) AS channel_revenue,
    SUM(total_profit) AS channel_profit,
    COUNT(order_id) AS channel_orders,
    ROUND((SUM(total_revenue) / (SELECT SUM(total_revenue) FROM sales)) * 100, 2) AS revenue_percentage
FROM sales
GROUP BY fulfillment_channel
ORDER BY channel_revenue DESC;

-- ------------------------------------------------------
-- Query 6: Monthly Revenue & Profit Trends
-- ------------------------------------------------------
SELECT
    year,
    month,
    month_name,
    SUM(total_revenue) AS monthly_revenue,
    SUM(total_profit) AS monthly_profit,
    COUNT(order_id) AS monthly_orders
FROM sales
GROUP BY year, month, month_name
ORDER BY year, month;

-- ------------------------------------------------------
-- Query 7: Seller Performance Ranking
-- ------------------------------------------------------
SELECT
    seller_id,
    SUM(total_revenue) AS seller_revenue,
    SUM(total_profit) AS seller_profit,
    COUNT(order_id) AS seller_orders
FROM sales
GROUP BY seller_id
ORDER BY seller_revenue DESC;

-- ------------------------------------------------------
-- Query 8: Quarterly Performance
-- ------------------------------------------------------
SELECT
    year,
    quarter,
    SUM(total_revenue) AS quarterly_revenue,
    SUM(total_profit) AS quarterly_profit,
    COUNT(order_id) AS quarterly_orders
FROM sales
GROUP BY year, quarter
ORDER BY year, quarter;

-- ------------------------------------------------------
-- Query 9: Top 10 Most Profitable Products
-- ------------------------------------------------------
SELECT
    product_id,
    product_name,
    category,
    SUM(total_profit) AS product_profit,
    AVG(profit_margin) AS avg_profit_margin
FROM sales
GROUP BY product_id, product_name, category
ORDER BY product_profit DESC
LIMIT 10;

-- ------------------------------------------------------
-- Query 10: Inventory Analysis
-- ------------------------------------------------------
SELECT
    product_id,
    product_name,
    inventory_level,
    SUM(quantity) AS units_sold,
    SUM(quantity) * 1.0 / inventory_level AS inventory_turnover_ratio
FROM sales
GROUP BY product_id, product_name, inventory_level
ORDER BY inventory_level ASC;

-- ------------------------------------------------------
-- Query 11: Advertising ROI by Product
-- ------------------------------------------------------
SELECT
    product_id,
    product_name,
    SUM(advertising_spend) AS total_ad_spend,
    SUM(total_profit) AS total_profit,
    CASE WHEN SUM(advertising_spend) > 0 THEN (SUM(total_profit) / SUM(advertising_spend)) * 100 ELSE 0 END AS ad_roi_percentage
FROM sales
GROUP BY product_id, product_name
ORDER BY ad_roi_percentage DESC;

-- ------------------------------------------------------
-- Query 12: Bottom 5 Products by Revenue
-- ------------------------------------------------------
SELECT
    product_id,
    product_name,
    category,
    SUM(total_revenue) AS product_revenue
FROM sales
GROUP BY product_id, product_name, category
ORDER BY product_revenue ASC
LIMIT 5;
