import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "expenses.csv"
FIELDNAMES = ["id", "date", "category", "description", "amount"]


def ensure_data_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    ensure_data_file()
    expenses = []
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["id"] = int(row["id"])
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def save_expenses(expenses):
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)


def get_next_id(expenses):
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


def read_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number.")


def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()
    amount = read_amount()

    expenses.append(
        {
            "id": get_next_id(expenses),
            "date": date,
            "category": category,
            "description": description,
            "amount": amount,
        }
    )
    save_expenses(expenses)
    print("Expense added successfully.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print()
    print(f"{'ID':<5}{'Date':<13}{'Category':<16}{'Description':<25}{'Amount'}")
    print("-" * 63)
    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['date']:<13}"
            f"{expense['category']:<16}"
            f"{expense['description']:<25}"
            f"Rs. {expense['amount']:.2f}"
        )


def search_by_category(expenses):
    category = input("Enter category to search: ").strip().lower()
    results = [
        expense
        for expense in expenses
        if expense["category"].lower() == category
    ]

    if not results:
        print("No expenses found for this category.")
        return

    view_expenses(results)


def view_total_spending(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Spending: Rs. {total:.2f}")


def view_category_summary(expenses):
    if not expenses:
        print("No expenses found.")
        return

    summary = {}
    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\nCategory Summary")
    for category, total in summary.items():
        print(f"{category:<16}Rs. {total:.2f}")


def delete_expense(expenses):
    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    updated_expenses = [
        expense for expense in expenses if expense["id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found.")
        return

    expenses.clear()
    expenses.extend(updated_expenses)
    save_expenses(expenses)
    print("Expense deleted successfully.")


def show_menu():
    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search by Category")
    print("4. View Total Spending")
    print("5. View Category Summary")
    print("6. Delete Expense")
    print("7. Exit")


def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            search_by_category(expenses)
        elif choice == "4":
            view_total_spending(expenses)
        elif choice == "5":
            view_category_summary(expenses)
        elif choice == "6":
            delete_expense(expenses)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose from 1 to 7.")


if __name__ == "__main__":
    main()

