import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/sales_data.csv")

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Calculate Total Sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n========== EXPLORATORY DATA ANALYSIS ==========")

# ==========================================
# 2. DISPLAY FIRST FIVE RECORDS
# ==========================================

print("\n1. FIRST FIVE ROWS:")
print(df.head())

# ==========================================
# 3. DATASET SHAPE
# ==========================================

print("\n2. DATASET SHAPE:")
print("Rows and Columns:", df.shape)

# ==========================================
# 4. DATASET INFORMATION
# ==========================================

print("\n3. DATASET INFORMATION:")
df.info()

# ==========================================
# 5. MISSING VALUES
# ==========================================

print("\n4. MISSING VALUES:")
print(df.isnull().sum())

# ==========================================
# 6. DUPLICATE RECORDS
# ==========================================

print("\n5. DUPLICATE RECORDS:")
print(df.duplicated().sum())

# ==========================================
# 7. STATISTICAL SUMMARY
# ==========================================

print("\n6. STATISTICAL SUMMARY:")
print(df.describe())

# ==========================================
# 8. INVALID VALUES
# ==========================================

print("\n7. INVALID QUANTITY VALUES:")
print(df[df["Quantity"] <= 0])

print("\n8. INVALID PRICE VALUES:")
print(df[df["Price"] <= 0])

# ==========================================
# 9. INVALID DATES
# ==========================================

print("\n9. INVALID DATE VALUES:")
print(df[df["Date"].isnull()])

# ==========================================
# 10. PRODUCT-WISE SALES
# ==========================================

product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\n10. PRODUCT-WISE SALES:")
print(product_sales)

# ==========================================
# 11. REGION-WISE SALES
# ==========================================

region_sales = df.groupby("Region")["Total_Sales"].sum()

print("\n11. REGION-WISE SALES:")
print(region_sales)

# ==========================================
# 12. MONTHLY SALES ANALYSIS
# ==========================================

df["Month"] = df["Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\n12. MONTHLY SALES:")
print(monthly_sales)

# ==========================================
# 13. TOTAL REVENUE
# ==========================================

total_revenue = df["Total_Sales"].sum()

print("\n13. TOTAL REVENUE:")
print("Rs.", total_revenue)

# ==========================================
# 14. AVERAGE SALES
# ==========================================

average_sales = df["Total_Sales"].mean()

print("\n14. AVERAGE SALES:")
print("Rs.", average_sales)

# ==========================================
# 15. HIGHEST REVENUE PRODUCT
# ==========================================

highest_product = product_sales.idxmax()

print("\n15. HIGHEST REVENUE PRODUCT:")
print(highest_product)

# ==========================================
# 16. BEST PERFORMING REGION
# ==========================================

best_region = region_sales.idxmax()

print("\n16. BEST PERFORMING REGION:")
print(best_region)

# ==========================================
# 17. FINAL BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print("Total Revenue: Rs.", total_revenue)
print("Average Transaction Value: Rs.", average_sales)
print("Top Product:", highest_product)
print("Top Region:", best_region)

print("\n========== EDA COMPLETED SUCCESSFULLY ==========")