import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

# 1. Non-correlated subquery
query1 = """
SELECT *
FROM sales
WHERE amount > (SELECT AVG(amount) FROM sales);
"""

# 2. Correlated subquery
query2 = """
SELECT *
FROM sales s
WHERE amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s.region
);
"""

# 3. Single CTE
query3 = """
WITH regional_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
)
SELECT * FROM regional_sales;
"""

# 4. Two chained CTEs
query4 = """
WITH regional_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
),
high_sales AS (
    SELECT *
    FROM regional_sales
    WHERE total_sales > 1000
)
SELECT * FROM high_sales;
"""

for i, query in enumerate([query1, query2, query3, query4], 1):
    print(f"QUERY {i}")
    print(pd.read_sql_query(query, conn))
    print()

conn.close()