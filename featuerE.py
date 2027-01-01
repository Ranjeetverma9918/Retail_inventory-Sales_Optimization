import pandas as pd
import numpy as np

# 1. Load datasets

branches = pd.read_csv('dim_branches.csv')
products = pd.read_csv('dim_products.csv')
suppliers = pd.read_csv('dim_suppliers.csv')
batches = pd.read_csv('fact_inventory_batches.csv')
sales = pd.read_csv('fact_pos_sales.csv')
print(sales)
print(products)
print(suppliers)
print(batches)
print(branches)

# 2. Remove duplicates & handle missing values

batches = batches.drop_duplicates()
sales['Discount_Pct'] = sales['Discount_Pct'].fillna(0.0)
print(sales['Discount_Pct'])

# 3. Date conversions

for col in ['Production_Date', 'Received_Date', 'Expiry_Date']:
    batches[col] = pd.to_datetime(batches[col])
sales['Sale_Date'] = pd.to_datetime(sales['Sale_Date'])
print(sales['Sale_Date'])

# 4. Data Quality Anomaly Flags

batches['Anomaly_Flag'] = 'CLEAN'
batches.loc[batches['Current_Stock_On_Hand'] < 0, 'Anomaly_Flag'] = 'NEGATIVE_STOCK'
batches.loc[batches['Expiry_Date'] < batches['Received_Date'], 'Anomaly_Flag'] = 'EXPIRY_BEFORE_RECEIVED'
print(batches['Anomaly_Flag'])
print(batches.loc[batches['Current_Stock_On_Hand'] < 0, 'Anomaly_Flag'])
print(batches.loc[batches['Expiry_Date'] < batches['Received_Date'], 'Anomaly_Flag'] )


# 5. Feature Engineering

batches['Lead_Time_Delay_Days'] = batches['Actual_Lead_Time_Days'] - batches['Contracted_Lead_Time_Days']
batches['Fill_Rate_Pct'] = np.where(batches['Qty_Ordered'] > 0, (batches['Qty_Received'] / batches['Qty_Ordered']) * 100, 0)
products['Unit_Margin_EGP'] = products['Unit_Price_EGP'] - products['Unit_Cost_EGP']
products['Margin_Pct'] = (products['Unit_Margin_EGP'] / products['Unit_Price_EGP']) * 100
print(batches['Lead_Time_Delay_Days'])
print(batches['Fill_Rate_Pct'])
print(products['Unit_Margin_EGP'])
print(products['Margin_Pct'])

# 6. Export Cleaned Data


print(batches.to_csv('clean_fact_inventory_batches.csv', index=False))
print(sales.to_csv('clean_fact_pos_sales.csv', index=False))
print(products.to_csv('clean_dim_products.csv', index=False))