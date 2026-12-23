import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

# 1. Create product dimension
conn.execute("""
CREATE TABLE IF NOT EXISTS products AS
SELECT DISTINCT product
FROM sales;
""")

# 2. Create region dimension
conn.execute("""
CREATE TABLE IF NOT EXISTS regions AS
SELECT DISTINCT region
FROM sales;
""")

# 3. Create date dimension
conn.execute("""
CREATE TABLE IF NOT EXISTS dates AS
SELECT DISTINCT sale_date
FROM sales;
""")

# 4. INNER JOIN sales with products
inner_query = """
SELECT s.id, s.product, s.region, s.amount, s.quantity
FROM sales s
INNER JOIN products p
ON s.product = p.product;
"""

# 5. LEFT JOIN regions with sales
left_query = """
SELECT r.region, s.product, s.amount, s.quantity
FROM regions r
LEFT JOIN sales s
ON r.region = s.region;
"""

# 6. INNER JOIN sales with dates
date_query = """
SELECT s.id, s.product, s.sale_date, s.amount
FROM sales s
INNER JOIN dates d
ON s.sale_date = d.sale_date;
"""

# Execute JOIN queries
inner_df = pd.read_sql_query(inner_query, conn)
left_df = pd.read_sql_query(left_query, conn)
date_df = pd.read_sql_query(date_query, conn)

# 7. Validate JOIN cardinality
original_rows = pd.read_sql_query(
    "SELECT * FROM sales", conn
).shape[0]

print("Original sales rows:", original_rows)
print("INNER JOIN rows:", len(inner_df))
print("DATE JOIN rows:", len(date_df))
print("Duplicate sales IDs:", inner_df["id"].duplicated().sum())

# 8. Display LEFT JOIN result
print("\nLEFT JOIN result:")
print(left_df)

# 9. Display DATE JOIN result
print("\nDATE JOIN result:")
print(date_df)

# 10. Export results
inner_df.to_csv("day2_inner_join.csv", index=False)
left_df.to_csv("day2_joined_regions.csv", index=False)
date_df.to_csv("day2_date_join.csv", index=False)

print("\nAll JOIN results exported successfully!")

conn.close()