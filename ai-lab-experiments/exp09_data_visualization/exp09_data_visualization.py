# Experiment 9: Data Visualization
# Using Pandas and Matplotlib
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Print every column of a table (wrapped to 80 characters)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 80)

# Folder that contains this script (keep the CSV file in the same folder)
BASE_DIR = Path(__file__).resolve().parent

# Folder where every graph is also saved as a PNG image
GRAPH_DIR = BASE_DIR / "graphs"
GRAPH_DIR.mkdir(exist_ok=True)

# Read the retail sales dataset and convert the Date column to dates
df = pd.read_csv(BASE_DIR / "experiment_9_retail_sales.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Calculate the revenue of each sale (units sold x unit price)
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

# Display the dataset with the new Revenue column
print("----- RETAIL SALES DATASET -----")
print(df)

# Display the total units sold and the total revenue
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", df["Revenue"].sum())

# Calculate the total revenue for each month
monthly_sales = df.groupby(df["Date"].dt.strftime("%Y-%m"))["Revenue"].sum()
print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Calculate the total revenue for each product category
category_sales = df.groupby("Category")["Revenue"].sum()
print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Calculate the total revenue for each region
region_sales = df.groupby("Region")["Revenue"].sum()
print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Line chart: monthly revenue trend
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.savefig(GRAPH_DIR / "1_monthly_revenue_line.png")
plt.show()

# Bar chart: revenue of each product category
plt.bar(category_sales.index, category_sales.values, color="lightgreen", edgecolor="black")
plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "2_category_revenue_bar.png")
plt.show()

# Pie chart: share of revenue from each region
plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%", startangle=90)
plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "3_region_revenue_pie.png")
plt.show()

# Scatter plot: relationship between units sold and revenue
plt.scatter(df["Units_Sold"], df["Revenue"], color="red")
plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "4_units_vs_revenue_scatter.png")
plt.show()

print("\nData Visualization Completed Successfully!")
