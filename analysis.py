import pandas as pd
df = pd.read_csv("data/finance.csv")

total_income = df[df["Type"] == "Income"]["Amount"].sum()

total_expense = df[df["Type"]  ==  "Expense"]["Amount"].sum()

savings = total_income - total_expense




expenses=df[df["Type"] == "Expense"]

highest_expense_data = expenses.loc[expenses["Amount"].idxmax()]
lowest_expense_data = expenses.loc[expenses["Amount"].idxmin()]
average_expense_value= expenses["Amount"].mean()

def financial_summary():
    print("\n financial summary")
    print(f"Total Income  : ₹{total_income}")
    print(f"total Expence : ₹{total_expense}")
    print(f"Savings       : ₹{savings}")

def highest_expense():
    print("\n Highest Expense")
    print(highest_expense_data)

def lowest_expense():
    print("\n Lowest Expense ")
    print(lowest_expense_data)


def average_expense():
    print(f"\nAverage Expense : ₹{average_expense_value:.2f}")


def transaction_count():
    income_count =len(df[df["Type"]=="Income"])
    expense_count =len(df[df["Type"]=="Expense"])
    print(f"income Transaction : {income_count}")
    print(f"Expense Transaction : {expense_count}")

if __name__ == "__main__":
    financial_summary()
    highest_expense()
    lowest_expense()
    average_expense()
    transaction_count()

#INCOME VS EXPENSE 

import pandas as pd 
import matplotlib.pyplot as plt
import os
df = pd.read_csv("data/finance.csv")
if not os.path.exists("images"):
    os.makedirs("images")
income = df[df["Type"] == "Income"]["Amount"].sum()
expense = df[df["Type"] == "Expense"]["Amount"].sum()
plt.figure(figsize=(6,5))
plt.bar(["Income","Expense"],[income,expense])
plt.title("Income vs Expense")
plt.ylabel("Amount (₹)")
plt.savefig("images/income_vs_expense.png")
plt.show()


# EXPENSE CATEGORY

expense_df = df[df["Type"]=="Expense"]
category = expense_df.groupby("Category")["Amount"].sum()
plt.figure(figsize=(8,5))
category.plot(kind="bar")
plt.title("Expenses by Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("images/category_expense.png")
plt.show()


# EXPENSE DISTRIBUTION (PIE CHART)

plt.figure(figsize=(6,6))
category.plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Expense Distrinution")
plt.savefig("images/expense_distribution.png")
plt.show()


# Monthly Expense Trend

df["Date"] = pd.to_datetime(df["Date"])
monthly = expense_df.groupby(df.loc[expense_df.index, "Date"].dt.month)["Amount"].sum()
plt.figure(figsize=(8,5))
monthly.plot(marker="o")
plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel("Expense")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/monthly_trend.png")
plt.show()

print(df.columns)