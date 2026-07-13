import pandas as pd
import matplotlib.pyplot as plt

# 1. Expense by Category (Bar Chart)
def dashboard():
    df=pd.read_csv("finance.csv")
    df=pd.to_datetime(df["adte"])
    expenses=df[df["Type"] == "Expense"].copy()

    category_expense = expenses.groupby("Category")["Amount"].sum()
    plt.figure(figsize=(8,5))
    category_expense.plot(kind="bar")
    plt.title("Expense by CAtegory")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

 # 2. Expense Distribution (Pie Chart)
    plt.figure(figsize=(8,5))
    category_expense.plot(kind="pie",autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

# 3. Monthly Expense Trend (Line Chart)
    expenses["Month"] = expenses["Date"].dt.to_period("M").astype(str)
    monthly_expense = expenses.groupby("Month")["Amount"].sum()    
    plt.figure(figsize=(8,5))
    monthly_expense.plot(kind="line",marker="o")
    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.grid(True)
    plt.tight_layout()
    plt.show()