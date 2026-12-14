import sqlite3, pandas as pd
pd.read_sql("SELECT order_id, c.customer_id, name, city, order_date, substr(order_date,1,7) AS month, category, amount FROM orders JOIN customers c USING(customer_id)", sqlite3.connect("shop.db")).to_csv("orders.csv", index=False)
