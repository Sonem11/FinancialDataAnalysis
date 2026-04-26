import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("finance.csv")

# Revenue chart
plt.bar(df["Month"], df["Revenue"], color="blue")
plt.xlabel("Month")
plt.ylabel("Revenue (€)")
plt.title("Revenue per Month")
plt.savefig("revenue.png")
plt.show()

# Expenses chart
plt.bar(df["Month"], df["Expenses"], color="red")
plt.xlabel("Month")
plt.ylabel("Expenses (€)")
plt.title("Expenses per Month")
plt.savefig("expenses.png")
plt.show()

# Profit chart
plt.bar(df["Month"], df["Profit"], color="green")
plt.xlabel("Month")
plt.ylabel("Profit (€)")
plt.title("Profit per Month")
plt.savefig("profit.png")
plt.show()
