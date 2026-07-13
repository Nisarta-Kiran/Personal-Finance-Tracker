from analysis import *
from dashboard import *

while True:
    print("\n personal Financial Tracker")
    print("1. Show Financial Summary")
    print("2. Show Highest Expense")
    print("3. Show Lowest Expense")
    print("4. Show Average Expense")
    print("5. Show Dashboard")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        financial_summary()
    elif choice == "2":
        highest_expense()
    elif choice == "3":
        lowest_expense
    elif choice == "4":
        average_expense()
    elif choice =="5":
        dashboard()
    elif choice == "6":
        print("Thank you for using Personal Finance Tracker.")
        break

    else:
        print("Invalid Choice")

