import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the database
conn = sqlite3.connect("../db/lesson.db")

# SQL query
query = """
    SELECT last_name, SUM(price * quantity) AS revenue
    FROM employees e
    JOIN orders o ON e.employee_id = o.employee_id
    JOIN line_items l ON o.order_id = l.order_id
    JOIN products p ON l.product_id = p.product_id
    GROUP BY e.employee_id
"""

# Load data into DataFrame
df = pd.read_sql_query(query, conn)
conn.close()

# Create bar chart
ax = df.plot(x='last_name', y='revenue', kind='bar', color='skyblue', legend=False)
ax.set_title('Revenue by Employee')
ax.set_xlabel('Employee Last Name')
ax.set_ylabel('Revenue ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()