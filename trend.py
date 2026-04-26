import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("finance.csv")

# Revenue trend
plt.plot(df["Month"], df["Revenue"], marker="o", color="blue")
plt.xlabel("Month")
plt.ylabel("Revenue (€)")
plt.title("Revenue Trend")
plt.grid(True)
plt.savefig("revenue_trend.png")
plt.show()

# Expenses trend
plt.plot(df["Month"], df["Expenses"], marker="o", color="red")
plt.xlabel("Month")
plt.ylabel("Expenses (€)")
plt.title("Expenses Trend")
plt.grid(True)
plt.savefig("expenses_trend.png")
plt.show()

# Profit trend
plt.plot(df["Month"], df["Profit"], marker="o", color="green")
plt.xlabel("Month")
plt.ylabel("Profit (€)")
plt.title("Profit Trend")
plt.grid(True)
plt.savefig("profit_trend.png")
plt.show()
