
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Region-wise sales
region_sales = df.groupby("Region")["Total_Sales"].sum()

print("Region-wise Sales:")
print(region_sales)

# Find highest revenue region
print("\nBest Performing Region:")
print(region_sales.idxmax())

# Create bar chart
region_sales.plot(kind="bar")

plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Total Sales (Rs)")
plt.tight_layout()

# Save chart
plt.savefig("charts/region_sales.png")

# Display chart
plt.show()
