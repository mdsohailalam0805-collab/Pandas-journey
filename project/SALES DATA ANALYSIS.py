# ============================================
# PANDAS PROJECT: SALES DATA ANALYSIS
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------
# 1. CREATE SAMPLE SALES DATA
# --------------------------------------------

data = {
    "Order_ID": range(1001, 1021),

    "Date": [
        "2025-01-05", "2025-01-08", "2025-01-12", "2025-01-15",
        "2025-01-20", "2025-01-25", "2025-02-02", "2025-02-07",
        "2025-02-10", "2025-02-15", "2025-02-20", "2025-02-25",
        "2025-03-01", "2025-03-05", "2025-03-10", "2025-03-15",
        "2025-03-20", "2025-03-25", "2025-03-28", "2025-03-30"
    ],

    "Customer": [
        "Rahul", "Aman", "Sohail", "Priya", "Neha",
        "Waseem", "Riya", "Aman", "Sohail", "Karan",
        "Priya", "Neha", "Rahul", "Waseem", "Riya",
        "Karan", "Sohail", "Aman", "Priya", "Rahul"
    ],

    "Product": [
        "Laptop", "Mobile", "Headphones", "Keyboard", "Mouse",
        "Laptop", "Mobile", "Monitor", "Headphones", "Keyboard",
        "Laptop", "Mouse", "Mobile", "Monitor", "Laptop",
        "Headphones", "Keyboard", "Mobile", "Mouse", "Laptop"
    ],

    "Category": [
        "Electronics", "Electronics", "Accessories", "Accessories",
        "Accessories", "Electronics", "Electronics", "Electronics",
        "Accessories", "Accessories", "Electronics", "Accessories",
        "Electronics", "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics", "Accessories", "Electronics"
    ],

    "Quantity": [
        2, 3, 5, 4, 6,
        1, 2, 3, 4, 5,
        1, 8, 2, 2, 1,
        6, 3, 4, 7, 2
    ],

    "Price": [
        55000, 20000, 1500, 1200, 700,
        60000, 22000, 15000, 1800, 1300,
        58000, 650, 21000, 16000, 62000,
        1700, 1100, 23000, 750, 59000
    ],

    "City": [
        "Delhi", "Mumbai", "Patna", "Delhi", "Purnea",
        "Mumbai", "Delhi", "Patna", "Purnea", "Delhi",
        "Mumbai", "Patna", "Delhi", "Purnea", "Mumbai",
        "Delhi", "Patna", "Mumbai", "Purnea", "Delhi"
    ]
}

df = pd.DataFrame(data)

# --------------------------------------------
# 2. BASIC DATA UNDERSTANDING
# --------------------------------------------

print("First 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# --------------------------------------------
# 3. CHECK MISSING VALUES
# --------------------------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# --------------------------------------------
# 4. CHECK DUPLICATES
# --------------------------------------------

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# --------------------------------------------
# 5. CONVERT DATE COLUMN
# --------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

print("\nDate Data Type:")
print(df["Date"].dtype)

# --------------------------------------------
# 6. CREATE TOTAL SALES COLUMN
# --------------------------------------------

df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nData with Total Sales:")
print(df.head())

# --------------------------------------------
# 7. TOTAL SALES
# --------------------------------------------

total_sales = df["Total_Sales"].sum()

print("\nTotal Sales:", total_sales)

# --------------------------------------------
# 8. AVERAGE SALES
# --------------------------------------------

average_sales = df["Total_Sales"].mean()

print("\nAverage Sales:", average_sales)

# --------------------------------------------
# 9. HIGHEST SALE
# --------------------------------------------

highest_sale = df.loc[df["Total_Sales"].idxmax()]

print("\nHighest Sale:")
print(highest_sale)

# --------------------------------------------
# 10. LOWEST SALE
# --------------------------------------------

lowest_sale = df.loc[df["Total_Sales"].idxmin()]

print("\nLowest Sale:")
print(lowest_sale)

# --------------------------------------------
# 11. SALES BY PRODUCT
# --------------------------------------------

product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nSales by Product:")
print(product_sales.sort_values(ascending=False))

# --------------------------------------------
# 12. SALES BY CATEGORY
# --------------------------------------------

category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nSales by Category:")
print(category_sales.sort_values(ascending=False))

# --------------------------------------------
# 13. SALES BY CITY
# --------------------------------------------

city_sales = df.groupby("City")["Total_Sales"].sum()

print("\nSales by City:")
print(city_sales.sort_values(ascending=False))

# --------------------------------------------
# 14. QUANTITY SOLD BY PRODUCT
# --------------------------------------------

product_quantity = df.groupby("Product")["Quantity"].sum()

print("\nQuantity Sold by Product:")
print(product_quantity.sort_values(ascending=False))

# --------------------------------------------
# 15. TOP CUSTOMERS
# --------------------------------------------

customer_sales = df.groupby("Customer")["Total_Sales"].sum()

print("\nCustomer Sales:")
print(customer_sales.sort_values(ascending=False))

# --------------------------------------------
# 16. MONTHLY SALES
# --------------------------------------------

df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# --------------------------------------------
# 17. BEST SELLING PRODUCT
# --------------------------------------------

best_product = product_quantity.idxmax()

print("\nBest Selling Product:", best_product)

# --------------------------------------------
# 18. BEST CITY
# --------------------------------------------

best_city = city_sales.idxmax()

print("\nBest Performing City:", best_city)

# --------------------------------------------
# 19. SORT DATA BY SALES
# --------------------------------------------

sorted_df = df.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\nTop 10 Sales:")
print(sorted_df.head(10))

# --------------------------------------------
# 20. FILTER HIGH VALUE ORDERS
# --------------------------------------------

high_value_orders = df[df["Total_Sales"] > 50000]

print("\nOrders Above 50,000:")
print(high_value_orders)

# --------------------------------------------
# 21. PRODUCT AND CITY ANALYSIS
# --------------------------------------------

product_city_sales = pd.pivot_table(
    df,
    values="Total_Sales",
    index="Product",
    columns="City",
    aggfunc="sum",
    fill_value=0
)

print("\nProduct vs City Sales:")
print(product_city_sales)

# --------------------------------------------
# 22. SALES VISUALIZATION
# --------------------------------------------

plt.figure(figsize=(10, 5))

product_sales.sort_values().plot(
    kind="barh"
)

plt.title("Sales by Product")
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.show()

# --------------------------------------------
# 23. CATEGORY VISUALIZATION
# --------------------------------------------

plt.figure(figsize=(7, 5))

category_sales.plot(
    kind="bar"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.show()

# --------------------------------------------
# 24. CITY SALES VISUALIZATION
# --------------------------------------------

plt.figure(figsize=(7, 5))

city_sales.plot(
    kind="bar"
)

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.show()

# --------------------------------------------
# 25. EXPORT FINAL DATA
# --------------------------------------------

df.to_csv(
    "final_sales_analysis.csv",
    index=False
)

print("\nProject Completed Successfully!")