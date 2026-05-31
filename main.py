#import libraries
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("dataset/Sales_Data.xlsx")

print(df.head())    #print top 5 rows 

print(df.shape)     #shows total no. of rows & column

print(df.info())

print(df.isnull().sum())     #check the null values

#Total Revenue
total_revenue = df["Sales"].sum()

print("\nTotal Revenue:")
print(total_revenue)

#Total Orders
total_orders = len(df)

print(f"Total Orders: {total_orders}")

#Average Order Value
average_order_value = df["Sales"].mean()

print(f"Average Order Value: ₹{average_order_value:,.2f}")

#Top Selling Product
top_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print(top_product)

top_product_name = top_product.idxmax()
top_product_sales = top_product.max()

print(f"Top Selling Product: {top_product_name}")
print(f"Revenue Generated: ₹{top_product_sales:,}")

#Monthly Sales Analysis
df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month_name()

print(df[["Date", "Month"]].head())

#Month-wise Sales
monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales)

#which month have the highest sale
highest_month = monthly_sales.idxmax()
highest_sales = monthly_sales.max()

print(f"Highest Sales Month: {highest_month}")
print(f"Sales Amount: ₹{highest_sales:,}")

#monthly sales chart
monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

#Graph
monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("output/monthly_sales.png")

plt.show()

#Top 5 Products Analysis
top_5_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Products:")
print(top_5_products)

#Graph
top_5_products.plot(kind="bar")

plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("output/top_5_products.png")

plt.show()

#Region-wise Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

print("\nRegion Wise Sales:")
print(region_sales)

#Top Region 
top_region = region_sales.idxmax()
top_region_sales = region_sales.max()

print(f"Top Region: {top_region}")
print(f"Revenue: ₹{top_region_sales:,}")

#Region-wise Graph
region_sales.plot(kind="bar")

plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("output/region_sales.png")

plt.show()

#Customer Analysis (Top Customers)
top_customers = df.groupby("Customer_Name")["Sales"].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Customers:")
print(top_customers)

#Graph
top_customers.plot(kind="bar")

plt.title("Top 5 Customers by Revenue")
plt.xlabel("Customer")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("output/top_customers.png")

plt.show()

#Category-wise Sales Analysis
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

print("\nCategory Wise Sales:")
print(category_sales)

#Graph
category_sales.plot(kind="bar")

plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("output/category_sales.png")

plt.show()

#Final Business Insights Code
print("\n===== BUSINESS INSIGHTS =====")

print(f"Total Revenue: ₹{df['Sales'].sum():,}")

print(f"Total Orders: {len(df)}")

print(f"Top Product: {top_product.idxmax()}")

print(f"Highest Sales Month: {monthly_sales.idxmax()}")

print(f"Top Region: {region_sales.idxmax()}")

print(f"Best Category: {category_sales.idxmax()}")