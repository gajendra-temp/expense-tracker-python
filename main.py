import json
import os

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    name = input("What did you buy? ")
    amount = float(input("How much did it cost? "))
    category = input("Category (food, travel, fun, other): ")
    expenses.append({"name": name, "amount": amount, "category": category})
    save_expenses(expenses)
    print("Saved!")


def list_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['name']} - {expense['amount']} ({expense['category']})")


def total_spent(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    print(f"Total spent: {total}")


def by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category in totals:
            totals[category] = totals[category] + expense["amount"]
        else:
            totals[category] = expense["amount"]
    if len(totals) == 0:
        print("Nothing to show.")
        return
    for category, amount in totals.items():
        print(f"{category}: {amount}")


def main():
    expenses = load_expenses()
    while True:
        print("\nExpense Tracker")
        print("1. Add expense")
        print("2. Show all expenses")
        print("3. Show total")
        print("4. Show by category")
        print("5. Quit")
        choice = input("Pick a number: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            total_spent(expenses)
        elif choice == "4":
            by_category(expenses)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("That is not a valid choice.")


if __name__ == "__main__":
    main()
