import sqlite3
import pandas as pd

conn = sqlite3.connect("joins_day2.db")
cursor = conn.cursor()

# Create tables
cursor.execute("DROP TABLE IF EXISTS employees")
cursor.execute("DROP TABLE IF EXISTS departments")

cursor.execute("""
CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT
)
""")

cursor.execute("""
CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT,
    department_id INTEGER,
    manager_id INTEGER
)
""")

# Insert sample data
departments = [
    (1, "HR"),
    (2, "IT"),
    (3, "Finance"),
    (4, "Marketing")
]

employees = [
    (101, "Asha", 1, None),
    (102, "Ravi", 2, 101),
    (103, "Priya", 2, 101),
    (104, "Kiran", 3, 102),
    (105, "Meena", None, 102)
]

cursor.executemany("INSERT INTO departments VALUES (?, ?)", departments)
cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?)", employees)

# INNER JOIN
print("\nINNER JOIN")
print(pd.read_sql_query("""
SELECT e.employee_name, d.department_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
""", conn))

# LEFT JOIN
print("\nLEFT JOIN")
print(pd.read_sql_query("""
SELECT e.employee_name, d.department_name
FROM employees e
LEFT JOIN departments d
ON e.department_id = d.department_id
""", conn))

# RIGHT JOIN (SQLite 3.39+)
print("\nRIGHT JOIN")
print(pd.read_sql_query("""
SELECT e.employee_name, d.department_name
FROM employees e
RIGHT JOIN departments d
ON e.department_id = d.department_id
""", conn))

# FULL OUTER JOIN (SQLite 3.39+)
print("\nFULL OUTER JOIN")
print(pd.read_sql_query("""
SELECT e.employee_name, d.department_name
FROM employees e
FULL OUTER JOIN departments d
ON e.department_id = d.department_id
""", conn))

# Remove duplicate rows from JOIN result
print("\nDISTINCT JOIN")
print(pd.read_sql_query("""
SELECT DISTINCT d.department_name
FROM employees e
JOIN departments d
ON e.department_id = d.department_id
""", conn))

# SELF JOIN
print("\nSELF JOIN")
print(pd.read_sql_query("""
SELECT e.employee_name AS employee,
       m.employee_name AS manager
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.employee_id
""", conn))

conn.close()
print("\nAll JOIN queries executed.")