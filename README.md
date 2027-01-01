# Retail Inventory & Sales Optimization (RISO)

An end-to-end data analytics project covering POS sales, branch economics, product pricing, inventory health/anomalies, and supplier reliability across **10 retail branches**, **600 SKUs**, and **40 suppliers** (currency: **EGP — Egyptian Pound**).

---

## Project Overview

This project transforms raw multi-table retail CSV data into actionable business intelligence using **Python**, **SQL**, and **Power BI**. It tracks executive profitability, rent efficiency, spoilage losses, data quality anomalies, and vendor SLA compliance.

### Key Highlights (From Dashboard)
- **Net Sales:** ~100M EGP
- **Gross Profit:** ~27M EGP (**27.3% Gross Margin**)
- **Total Orders:** 137K | **Units Sold:** 346K
- **Store Footprint:** 12,800 Sqm across 5 cities (Cairo, Alexandria, Giza, Port Said, Mansoura)
- **Total Monthly Rent:** 1.74M EGP (7.84K EGP Sales per Sqm)
- **Inventory Batches Audited:** 25,000 total (**23,715 CLEAN**, **850 EXPIRY_BEFORE_RECEIVED**, **435 NEGATIVE_STOCK**)
- **Stock on Hand:** 232K Units | **Spoilage Loss:** 42M EGP

---

## Tech Stack & Workflow

| Tool | Role |
| :--- | :--- |
| **Python (Pandas, Matplotlib, Seaborn)** | Data cleaning, deduplication, null handling (`Discount_Pct`), anomaly flagging (`NEGATIVE_STOCK`, `EXPIRY_BEFORE_RECEIVED`), and feature engineering. |
| **SQL** | Star Schema modeling, joins, data-quality validation checks, and business aggregations. |
| **Power BI & DAX** | Interactive 5-page dashboard (+ Batch Drill-through page), custom KPI measures, and conditional formatting. |

---

## Data Model (Star Schema)

- **Dimension Tables:**
  - `dim_branches` — Branch details, city, format, store area (Sqm), monthly rent (EGP).
  - `clean_dim_products` — 600 SKUs, 7 categories, storage conditions (`Ambient`, `Cold Chain (0-4C)`, `Cold Chain (2-8C)`, `Temp Controlled (<25C)`), unit cost & price.
  - `dim_suppliers` — 40 suppliers, reliability tiers (`Tier 1/2/3`), contracted vs. actual lead times, fill rates.
- **Fact Tables:**
  - `clean_fact_pos_sales` — Order-level sales, units sold, discounts, dates.
  - `fact_inventory_batches` — 25,000 inventory batches, stock on hand, spoiled/damaged units, anomaly flags.

---

## Power BI Dashboard Reports

1. **Executive Sales & Revenue Overview**
   - KPI Cards: Net Sales EGP, Total Orders, Units Sold, Gross Margin %, Gross Profit EGP.
   - Category-wise revenue, city-wise branch count, monthly Net Sales & Profit trends, and Date/Branch/City/Category slicers.
2. **Branch & Format Profitability**
   - Rent-to-Sales ratio, Total & Monthly Rent EGP, Sales per Sqm, and Branch Economics Scorecard.
   - Sales vs. Rent combo chart and Store Area vs. Gross Profit analysis.
3. **Product, Pricing & Discount Deep-Dive**
   - Margin % vs. Discount % scatter plot across storage conditions.
   - Pricing & Revenue matrix and Pareto chart of top SKUs.
4. **Inventory Health, Expiry & Anomaly Monitor**
   - Highlights `CLEAN`, `EXPIRY_BEFORE_RECEIVED`, and `NEGATIVE_STOCK` batches.
   - Spoilage Loss EGP by storage condition and aging/stock-on-hand table.
5. **Supplier Lead Time & Fill-Rate Scorecard**
   - Delay Days vs. Fill Rate scatter plot, top delayed suppliers, and SLA Compliance table.
6. **Batch Drill-through Page**
   - Batch-level audit view (`Batch_ID`, ordered vs. received qty, fill rate, spoiled units, stock value in EGP).

---

## Sample SQL Queries

```sql
-- 1. Top 5 Best-Selling Products
SELECT p.Product_Name, SUM(s.Units_Sold) AS Total_Units
FROM clean_fact_pos_sales s
JOIN clean_dim_products p ON s.Product_ID = p.Product_ID
GROUP BY p.Product_Name
ORDER BY Total_Units DESC
LIMIT 5;

-- 2. Supplier-wise Spoiled Units
SELECT sup.Supplier_Name, SUM(ib.Spoiled_Or_Damaged_Units) AS Spoiled_Units
FROM fact_inventory_batches ib
JOIN dim_suppliers sup ON ib.Supplier_ID = sup.Supplier_ID
GROUP BY sup.Supplier_Name
ORDER BY Spoiled_Units DESC;
Net Revenue = 
SUMX(
    clean_fact_pos_sales,
    VAR d = COALESCE(clean_fact_pos_sales[Discount_Pct], 0)
    VAR d_clean = IF(d > 1, d / 100, d)
    RETURN
        clean_fact_pos_sales[Units_Sold]
            * RELATED(clean_dim_products[Unit_Price_EGP])
            * (1 - d_clean)
)

Total COGS = 
SUMX(
    clean_fact_pos_sales,
    clean_fact_pos_sales[Units_Sold] * RELATED(clean_dim_products[Unit_Cost_EGP])
)

Gross Profit = [Net Revenue] - [Total COGS]

Gross Margin % = DIVIDE([Gross Profit], [Net Revenue], 0)
