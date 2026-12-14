import pandas as pd
df = pd.read_csv("orders.csv")
print("Q1 Total sales:", df.amount.sum())
print("Q2 Average order value:", round(df.amount.mean()))
print("Q3 Sales by city:", df.groupby("city").amount.sum().sort_values(ascending=False), sep="\n")
print("Q4 Sales by month:", df.groupby("month").amount.sum(), sep="\n")
print("Q5 Top 5 customers:", df.groupby("name").amount.sum().nlargest(5), sep="\n")
