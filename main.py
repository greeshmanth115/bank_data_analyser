import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class Bank:
    def __init__(self,name,date,data):
        self.name = name
        self.date = date
        self.data = data

    def total(self):
        print(f"{self.name:15} : {self.data.sum()}")

    def minimum(self):
        min_index = np.argmin(self.data)
        print(f"\n{self.name:20} : {np.min(self.data):5} --> {self.date[min_index]}")

    def maximum(self):
        max_index = np.argmax(self.data)
        print(f"\n{self.name:20} : {np.max(self.data):5} --> {self.date[max_index]}")

    def remaining(self):
        print(f"\n{self.name:15} : {self.data}")

#==================== Data Extraction ===========================
#-------------------- Basic Extraction --------------------------
bank = pd.read_csv("bank_transactions_2025.csv")

date = np.array(bank["date"])

income_type = bank[bank["type"]=="Income"]
expense_type = bank[bank["type"]=="Expense"]

income = income_type["amount"]
expense = expense_type["amount"]

remaining_am = income.sum() - expense.sum()

income_date = np.array(income_type["date"])
expense_date = np.array(expense_type["date"])

#------------------ Category Extration --------------------------
food_type = bank[bank["category"]=="Food"]
food = food_type["amount"]
travel_type = bank[bank["category"]=="Travel"]
travel = travel_type["amount"]
shopping_type = bank[bank["category"]=="Shopping"]
shopping = shopping_type["amount"]
bills_type = bank[bank["category"]=="Bills"]
bills = bills_type["amount"]
entertainment_type = bank[bank["category"]=="Entertainment"]
entertainment = entertainment_type["amount"]
health_type = bank[bank["category"]=="Health"]
health = health_type["amount"]

#-------------------- Payment Type Extraction -------------------------
upi_type = bank[bank["payment_method"]=="UPI"]
upi = upi_type["amount"]
credit_type = bank[bank["payment_method"]=="Credit Card"]
credit = credit_type["amount"]
debit_type = bank[bank["payment_method"]=="Debit Card"]
debit = debit_type["amount"]
cash_type = bank[bank["payment_method"]=="Cash"]
cash= cash_type["amount"]
bank_transfer_type = bank[(bank["payment_method"]=="Bank Transfer") & (bank["type"]=="Expense")]
bank_transfer = bank_transfer_type["amount"]

#------------------------ Insertion of basic data into class -------------------------
total_income = Bank("Total Income",date,income)
total_expense = Bank("Total Expense",date,expense)
remaining_amount = Bank("Remaining",date,remaining_am)
higest = Bank("Highest Transaction",expense_date,expense)
lowest = Bank("Lowest Transaction",expense_date,expense)

#---------------------- Insertion of category data into class --------------------------
food_total = Bank("Food",date,food)
travel_total = Bank("Travel",date,travel)
shopping_total = Bank("Shopping",date,shopping)
bills_total = Bank("Bills",date,bills)
entertainment_total = Bank("Entertainment",date,entertainment)
health_total = Bank("Health",date,health)

#---------------------- Insertion of Payment type data into class -------------------------
upi_total = Bank("UPI",date,upi)
credit_total = Bank("Credit Card",date,credit)
debit_total  = Bank("Debit Card",date,debit)
cash_total  = Bank("Cash",date,cash)
bank_transfer_total  = Bank("Bank Transfer",date,bank_transfer)

#======================== Printing Values =====================================
print("\n================ Account Details ================")
print()
total_income.total()
total_expense.total()
remaining_amount.remaining()
higest.maximum()
lowest.minimum()

print("\n================ Category Analysis ================")
print()
food_total.total()
travel_total.total()
shopping_total.total()
bills_total.total()
entertainment_total.total()
health_total.total()

#------------------------------ Convert into month format -------------------------------
bank["date"] = pd.to_datetime(bank["date"])

monthly_expense = bank[bank["type"] == "Expense"].groupby(bank["date"].dt.month)["amount"].sum()

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December" 
]

print("\n================ Monthly Analysis ================")
print()
for month in monthly_expense.index:
    print(f"{months[month - 1]:15} : ₹{monthly_expense[month]}")

print("\n================ Payment Type ================\n")
upi_total.total()
credit_total.total()
debit_total.total()
cash_total.total()
bank_transfer_total.total()

print("\n================================================")

#=========================== For graph =============================
exp = [food.sum(), travel.sum(), shopping.sum(),
       bills.sum(), entertainment.sum(), health.sum()]

n_exp = ["Food", "Travel", "Shopping",
         "Bills", "Entertainment", "Health"]

#-------------------------------- First subplot ----------------------------------
plt.subplot(1, 2, 1)
plt.plot(monthly_expense.index, monthly_expense.values, marker="o")
plt.xlabel("Months")
plt.ylabel("Expenses")
plt.title("Monthly Expenses")
plt.grid(True)
plt.xticks(range(1, 13))

#---------------------------------- Second subplot ---------------------------------
plt.subplot(1, 2, 2)
plt.bar(n_exp, exp)
plt.title("Category-wise Expenses")
plt.xlabel("Category")
plt.ylabel("Expenses")
plt.tight_layout()
plt.show()
