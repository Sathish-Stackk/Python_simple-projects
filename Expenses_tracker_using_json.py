
import json
import os

FILE = "expenses.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    name = input("Expense name: ")
    amount = float(input("Amount: "))

    expenses.append({
        "name": name,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense saved successfully!")

def show_summary(expenses):
    total = sum(item["amount"] for item in expenses)

    print("\n--- Expense Summary ---")
    for item in expenses:
        print(f"{item['name']}: ₹{item['amount']:.2f}")

    print(f"\nTotal Expenses: ₹{total:.2f}")

expenses = load_expenses()

while True:
    print("\n1. Add Expense")
    print("2. View Summary")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_summary(expenses)
    elif choice == "3":
        break
    else:
        print("Invalid choice!")
      
