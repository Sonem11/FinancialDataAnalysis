import pandas as pd

# Load dataset
df = pd.read_csv("finance.csv")

# Basic calculations
total_revenue = df["Revenue"].sum()
average_expenses = df["Expenses"].mean()
average_profit = df["Profit"].mean()
profit_margin = (df["Profit"].sum() / df["Revenue"].sum()) * 100

print(df)
print("Total Revenue:", total_revenue)
print("Average Expenses:", average_expenses)
print("Average Profit:", average_profit)
print("Overall Profit Margin: {:.2f}%".format(profit_margin))
