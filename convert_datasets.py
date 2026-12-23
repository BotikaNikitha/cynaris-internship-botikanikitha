import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

df = pd.read_sql_query("SELECT * FROM sales", conn)

df.to_csv("all_sales.csv", index=False)

print("CSV created successfully!")
print(df.head())

conn.close()