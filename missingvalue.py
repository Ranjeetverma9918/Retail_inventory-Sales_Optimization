import pandas as pd
import numpy as npl
import matplotlib.pyplot as plt
import seaborn as sns
brance = pd.read_csv("dim_branches.csv")
product = pd.read_csv("dim_products.csv")
supplier = pd.read_csv("dim_suppliers.csv")
fact_inventory = pd.read_csv("fact_inventory_batches.csv")
sales = pd.read_csv("fact_pos_sales.csv")

print("Branch Details",brance.info())
print("product Details",product.info())
print("supplier Details",supplier.info())
print("fact_inventory Details",fact_inventory.info())
print("sales Details",sales.info())

print("Total Duplicated :",brance.duplicated().sum())
print("Total Duplicated :",product.duplicated().sum())
print("Total Duplicated :",supplier.duplicated().sum())
print("Total Duplicated :",fact_inventory.duplicated().sum())
print("Total Duplicated :",sales.duplicated().sum())
print(fact_inventory.drop_duplicates(inplace=True))
print(sales.drop_duplicates(inplace=True))

print(fact_inventory.isna().sum())
print(sales.isna().sum())



print("sales Details",sales.info())
print(sales.describe())
print("fact_inventory Details",fact_inventory.info())
print(fact_inventory.describe())



#-----EDA(Exploratory Data Analysis....!!)-----

print(fact_inventory.columns)
print(sales.columns)
ax = sns.countplot(x='Branch_ID', data=sales)
ax.bar_label(ax.containers[0])
plt.tight_layout()
plt.show()

ax = sns.countplot(x='City', data=brance)
ax.bar_label(ax.containers[0])
plt.tight_layout()
plt.show()

# 1. Date ko datetime mein badlein (invalid dates NaT ban jayengi)
sales["Sale_Date"] = pd.to_datetime(sales["Sale_Date"], errors="coerce")

# 2. Sirf year ka column banayein (nullable integer taaki NaN/NaT pe crash na ho)
sales["Sale_Year"] = sales["Sale_Date"].dt.year.astype("Int64")

# 3. Chart plot karein
ax = sns.countplot(data=sales, x="Branch_ID", hue="Sale_Year")
plt.xlabel("Year")
plt.tight_layout()
plt.show()