import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

# Fill null values
df["Product"] = df["Product"].fillna("Unknown")
df["Category"] = df["Category"].fillna("Others")
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Quantity"] = df["Quantity"].fillna(0)

# Remove duplicates
df = df.drop_duplicates()

# Create Sales column
df["Sales"] = df["Price"] * df["Quantity"]

# Total Sales
total_sales = df["Sales"].sum()

# Best Product
best_sale_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

# Convert date to month
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# Monthly Sales
monthly_sales = df.groupby("Month")["Sales"].sum()

# Output
print("Total Sales: ₹", round(total_sales, 2))
print("\nTop Selling Products:\n", best_sale_product)
print("\nMonthly Sales:\n", monthly_sales)

# Top products
plt.figure(figsize=(12,6))  # Bigger graph

best_sale_product.plot(kind="bar")

plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")

# Show all labels properly
plt.xticks(rotation=45, ha='right')

plt.tight_layout()

plt.figure(figsize=(10,5))

monthly_sales.plot(kind="line", marker="o",color="black")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.xticks(monthly_sales.index)

for x, y in zip(monthly_sales.index, monthly_sales.values):
    plt.text(x, y, f"M{x}: {int(y)}", ha='center', va='bottom')

plt.show()
