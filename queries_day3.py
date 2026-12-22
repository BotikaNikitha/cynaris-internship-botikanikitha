import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

queries = {
    "1. COUNT": """
        SELECT COUNT(*) AS total_sales FROM sales;
    """,

    "2. SUM": """
        SELECT SUM(amount) AS total_amount FROM sales;
    """,

    "3. AVG": """
        SELECT AVG(amount) AS average_amount FROM sales;
    """,

    "4. MAX": """
        SELECT MAX(amount) AS highest_sale FROM sales;
    """,

    "5. MIN": """
        SELECT MIN(amount) AS lowest_sale FROM sales;
    """,

    "6. GROUP BY region": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales GROUP BY region;
    """,

    "7. GROUP BY product": """
        SELECT product, COUNT(*) AS total_orders
        FROM sales GROUP BY product;
    """,

    "8. HAVING": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales
        GROUP BY region
        HAVING SUM(amount) > 1000;
    """,

    "9. GROUP BY month": """
        SELECT strftime('%Y-%m', sale_date) AS month,
               SUM(amount) AS monthly_sales
        FROM sales
        GROUP BY month;
    """,

    "10. WINDOW FUNCTION": """
        SELECT product, region, amount,
               SUM(amount) OVER (PARTITION BY region) AS region_total
        FROM sales;
    """
}

for title, query in queries.items():
    print("\\n", title)
    print(pd.read_sql_query(query, conn))

conn.close()