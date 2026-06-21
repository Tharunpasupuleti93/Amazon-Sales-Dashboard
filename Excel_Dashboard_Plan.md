
# Excel Dashboard Plan - Amazon Sales Analysis

## Pivot Tables
1. **Pivot Table 1**: Revenue by Category (Rows: Category, Values: Sum of total_revenue)
2. **Pivot Table 2**: Revenue by Region (Rows: Region, Values: Sum of total_revenue)
3. **Pivot Table 3**: Monthly Revenue Trends (Rows: Month, Values: Sum of total_revenue)
4. **Pivot Table 4**: FBA vs FBM Comparison (Rows: fulfillment_channel, Values: Sum of total_revenue)
5. **Pivot Table 5**: Top 10 Products (Rows: product_name, Values: Sum of total_revenue, Sort: Descending)

## Charts
1. **Column Chart**: Revenue by Category (from Pivot 1)
2. **Bar Chart**: Revenue by Region (from Pivot 2)
3. **Line Chart**: Monthly Revenue Trends (from Pivot 3)
4. **Donut Chart**: FBA vs FBM (from Pivot 4)

## Dashboard Layout (One Sheet)
```
+---------------------+---------------------+---------------------+---------------------+
|  KPI: Total Revenue |  KPI: Total Profit  |  KPI: Total Orders  | KPI: Total Quantity |
+---------------------+---------------------+---------------------+---------------------+
|                                                                                         |
|      Column Chart: Revenue by Category      |      Donut Chart: FBA vs FBM      |
|                                                                                         |
+---------------------------------------------------+----------------------------------+
|                                                                                         |
|      Line Chart: Monthly Revenue Trends      |      Bar Chart: Revenue by Region |
|                                                                                         |
+---------------------------------------------------+----------------------------------+
|                                                                                         |
|                    Slicers: [Date] [Region] [Category]                              |
+---------------------------------------------------------------------------------------+
```
