
Select * from dim_branches;
Select * from clean_dim_products;
Select * from dim_suppliers;
Select * from clean_fact_inventory_batches;
Select * from clean_fact_pos_sales;

-- Branch Revenue & Profitability Ranking
SELECT 
    b.Branch_Name, 
    b.City,
    ROUND(SUM(s.Units_Sold * p.Unit_Price_EGP * (1 - s.Discount_Pct/100)), 2) AS Net_Revenue,
    ROUND(SUM(s.Units_Sold * (p.Unit_Price_EGP * (1 - s.Discount_Pct/100) - p.Unit_Cost_EGP)), 2) AS Net_Profit
FROM clean_fact_pos_sales s
JOIN dim_branches b ON s.Branch_ID = b.Branch_ID
JOIN clean_dim_products p ON s.Product_ID = p.Product_ID
GROUP BY b.Branch_Name, b.City
ORDER BY Net_Revenue DESC;
-- Supplier Performance (Lead Time Delay & Spoilage)
SELECT 
    sup.Supplier_Name,
    sup.Reliability_Tier,
    ROUND(AVG(ib.Lead_Time_Delay_Days), 2) AS Avg_Delay_Days,
    SUM(ib.Spoiled_Or_Damaged_Units) AS Total_Spoiled_Units
FROM clean_fact_inventory_batches ib
JOIN dim_suppliers sup ON ib.Supplier_ID = sup.Supplier_ID
WHERE ib.Anomaly_Flag = 'CLEAN'
GROUP BY sup.Supplier_Name, sup.Reliability_Tier
ORDER BY Avg_Delay_Days DESC;

-- Data Quality Audit Summary.....

SELECT Anomaly_Flag, COUNT(*) AS Batch_Count
FROM clean_fact_inventory_batches
GROUP BY Anomaly_Flag;

-- Best-Selling Products......

SELECT p.Product_Name, SUM(s.Units_Sold) AS Total_Units
FROM clean_fact_pos_sales s
JOIN clean_dim_products p ON s.Product_ID = p.Product_ID
GROUP BY p.Product_Name
ORDER BY Total_Units DESC
LIMIT 5;

-- Category-wise Total Sales Units......

SELECT p.Category, SUM(s.Units_Sold) AS Total_Units
FROM clean_fact_pos_sales s
JOIN clean_dim_products p ON s.Product_ID = p.Product_ID
GROUP BY p.Category
ORDER BY Total_Units DESC;

-- Missing Discount Wali Rows Count.....

SELECT COUNT(*) AS Missing_Discount_Rows
FROM clean_fact_pos_sales
WHERE Discount_Pct IS NULL;

-- Supplier-wise Spoiled Units....

SELECT sup.Supplier_Name, SUM(ib.Spoiled_Or_Damaged_Units) AS Spoiled_Units
FROM clean_fact_inventory_batches ib
JOIN dim_suppliers sup ON ib.Supplier_ID = sup.Supplier_ID
GROUP BY sup.Supplier_Name
ORDER BY Spoiled_Units DESC;
SELECT sup.Supplier_Name, SUM(ib.Spoiled_Or_Damaged_Units) AS Spoiled_Units
FROM clean_fact_inventory_batches ib
JOIN dim_suppliers sup ON ib.Supplier_ID = sup.Supplier_ID
GROUP BY sup.Supplier_Name
ORDER BY Spoiled_Units DESC;

-- Branch-wise Total Units Sold.....

SELECT b.Branch_Name, SUM(s.Units_Sold) AS Total_Units
FROM clean_fact_pos_sales s
JOIN dim_branches b ON s.Branch_ID = b.Branch_ID
GROUP BY b.Branch_Name
ORDER BY Total_Units DESC;

-- Low Stock / Zero Stock Batches Count......

SELECT COUNT(*) AS Low_Stock_Batches
FROM clean_fact_inventory_batches
WHERE Current_Stock_On_Hand <= 0;
