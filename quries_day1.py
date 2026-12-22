import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Create sales table
cursor.execute("DROP TABLE IF EXISTS sales")

cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount REAL,
    sale_date DATE,
    quantity INTEGER,
    discount REAL
)
""")

# Insert sample sales records
data = [
    (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
    (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
    (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
    (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
    (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
    (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
    (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
    (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
    (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
    (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
    (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
    (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
]

cursor.executemany(
    "INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)", data
)
conn.commit()

# 10 SELECT queries

queries = {
    "Query 1 - All sales":
        "SELECT * FROM sales",

    "Query 2 - North region":
        "SELECT * FROM sales WHERE region = 'North'",

    "Query 3 - AND operator":
        "SELECT * FROM sales WHERE region = 'North' AND amount > 30000",

    "Query 4 - OR operator":
        "SELECT * FROM sales WHERE region = 'North' OR region = 'South'",

    "Query 5 - NOT operator":
        "SELECT * FROM sales WHERE NOT region = 'East'",

    "Query 6 - LIKE operator":
        "SELECT * FROM sales WHERE product LIKE 'Lap%'",

    "Query 7 - IN operator":
        "SELECT * FROM sales WHERE product IN ('Laptop', 'Phone')",

    "Query 8 - BETWEEN operator":
        "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000",

    "Query 9 - IS NULL operator":
        "SELECT * FROM sales WHERE discount IS NULL",

    "Query 10 - Quantity condition":
        "SELECT * FROM sales WHERE quantity >= 5"
}

for title, sql in queries.items():
    print("\n", title)
    result = pd.read_sql(sql, conn)
    print(result)

# Export one result to CSV
result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'", conn
)

result.to_csv("north_sales.csv", index=False)

print("\nCSV exported successfully!")

conn.close()