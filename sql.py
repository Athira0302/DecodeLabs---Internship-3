

import pandas as pd
import sqlite3

# ==========================
# STEP 1: Load Dataset
# ==========================
file_path = "Dataset for Data Analytics (1).xlsx"

df = pd.read_excel(file_path)

# ==========================
# STEP 2: Create SQLite Database
# ==========================
conn = sqlite3.connect("ecommerce_analysis.db")

df.to_sql(
    "orders",
    conn,
    if_exists="replace",
    index=False
)

cursor = conn.cursor()

print("=" * 60)
print("PROJECT 3 - SQL DATA ANALYSIS")
print("=" * 60)

# ==========================
# QUERY 1: View First 10 Records
# ==========================
print("\n1. FIRST 10 RECORDS")
query1 = """
SELECT *
FROM orders
LIMIT 10;
"""
print(pd.read_sql(query1, conn))

# ==========================
# QUERY 2: Delivered Orders
# ==========================
print("\n2. DELIVERED ORDERS")
query2 = """
SELECT OrderID, Product, TotalPrice
FROM orders
WHERE OrderStatus = 'Delivered';
"""
print(pd.read_sql(query2, conn).head())

# ==========================
# QUERY 3: Orders Sorted by Total Price
# ==========================
print("\n3. TOP 10 MOST EXPENSIVE ORDERS")
query3 = """
SELECT OrderID, Product, TotalPrice
FROM orders
ORDER BY TotalPrice DESC
LIMIT 10;
"""
print(pd.read_sql(query3, conn))

# ==========================
# QUERY 4: Total Orders
# ==========================
print("\n4. TOTAL NUMBER OF ORDERS")
query4 = """
SELECT COUNT(*) AS Total_Orders
FROM orders;
"""
print(pd.read_sql(query4, conn))

# ==========================
# QUERY 5: Total Revenue
# ==========================
print("\n5. TOTAL REVENUE")
query5 = """
SELECT SUM(TotalPrice) AS Total_Revenue
FROM orders;
"""
print(pd.read_sql(query5, conn))

# ==========================
# QUERY 6: Average Order Value
# ==========================
print("\n6. AVERAGE ORDER VALUE")
query6 = """
SELECT AVG(TotalPrice) AS Average_Order_Value
FROM orders;
"""
print(pd.read_sql(query6, conn))

# ==========================
# QUERY 7: Product-wise Sales
# ==========================
print("\n7. PRODUCT-WISE SALES")
query7 = """
SELECT
    Product,
    COUNT(*) AS Total_Orders,
    SUM(TotalPrice) AS Revenue,
    AVG(TotalPrice) AS Avg_Order_Value
FROM orders
GROUP BY Product
ORDER BY Revenue DESC;
"""
print(pd.read_sql(query7, conn))

# ==========================
# QUERY 8: Payment Method Analysis
# ==========================
print("\n8. PAYMENT METHOD ANALYSIS")
query8 = """
SELECT
    PaymentMethod,
    COUNT(*) AS Orders_Count,
    SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY PaymentMethod
ORDER BY Revenue DESC;
"""
print(pd.read_sql(query8, conn))

# ==========================
# QUERY 9: Order Status Analysis
# ==========================
print("\n9. ORDER STATUS ANALYSIS")
query9 = """
SELECT
    OrderStatus,
    COUNT(*) AS Total_Orders
FROM orders
GROUP BY OrderStatus
ORDER BY Total_Orders DESC;
"""
print(pd.read_sql(query9, conn))

# ==========================
# QUERY 10: Referral Source Analysis
# ==========================
print("\n10. REFERRAL SOURCE PERFORMANCE")
query10 = """
SELECT
    ReferralSource,
    COUNT(*) AS Orders,
    SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY ReferralSource
ORDER BY Revenue DESC;
"""
print(pd.read_sql(query10, conn))

# ==========================
# QUERY 11: Coupon Usage Analysis
# ==========================
print("\n11. COUPON CODE ANALYSIS")
query11 = """
SELECT
    CouponCode,
    COUNT(*) AS Times_Used,
    SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY CouponCode
ORDER BY Revenue DESC;
"""
print(pd.read_sql(query11, conn))

# ==========================
# QUERY 12: Top Selling Products by Quantity
# ==========================
print("\n12. TOP SELLING PRODUCTS")
query12 = """
SELECT
    Product,
    SUM(Quantity) AS Total_Quantity_Sold
FROM orders
GROUP BY Product
ORDER BY Total_Quantity_Sold DESC;
"""
print(pd.read_sql(query12, conn))

# ==========================
# QUERY 13: Highest Revenue Products
# ==========================
print("\n13. HIGHEST REVENUE GENERATING PRODUCTS")
query13 = """
SELECT
    Product,
    SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY Product
ORDER BY Revenue DESC;
"""
print(pd.read_sql(query13, conn))

# ==========================
# QUERY 14: Orders Above Average Value
# ==========================
print("\n14. ORDERS ABOVE AVERAGE VALUE")
query14 = """
SELECT OrderID, Product, TotalPrice
FROM orders
WHERE TotalPrice >
(
    SELECT AVG(TotalPrice)
    FROM orders
)
ORDER BY TotalPrice DESC;
"""
print(pd.read_sql(query14, conn).head(10))

# ==========================
# QUERY 15: Monthly Revenue Trend
# ==========================
print("\n15. MONTHLY REVENUE TREND")
query15 = """
SELECT
    strftime('%Y-%m', Date) AS Month,
    SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY Month
ORDER BY Month;
"""
print(pd.read_sql(query15, conn))

# ==========================
# Close Connection
# ==========================
conn.close()

print("\nAnalysis Completed Successfully!")