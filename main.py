from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import save_to_json, load_from_json, export_to_csv
from finance_tracker.reports import monthly_summary, category_breakdown

def menu():
    manager = ExpenseManager()
    manager.expenses = load_from_json()

    while True:
        print("\n--- Finance Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses")
        print("4. Monthly Summary")
        print("5. Category Breakdown")
        print("6. Export to CSV")
        print("7. Save & Exit")

        choice = input("Choose: ")

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ")
            amount = float(input("Amount: "))
            category = input("Category: ")
            description = input("Description: ")
            manager.add_expense(Expense(date, amount, category, description))

        elif choice == "2":
            for i, e in enumerate(manager.expenses):
                print(i, e.date, e.amount, e.category, e.description)

        elif choice == "3":
            keyword = input("Search keyword: ")
            results = manager.search_expenses(keyword)
            for e in results:
                print(e.date, e.amount, e.category, e.description)

        elif choice == "4":
            summary = monthly_summary(manager.expenses)
            for month, total in summary.items():
                print(month, ":", total)

        elif choice == "5":
            breakdown = category_breakdown(manager.expenses)
            for cat, total in breakdown.items():
                print(cat, ":", total)

        elif choice == "6":
            export_to_csv(manager.expenses)
            print("Exported to expenses.csv")

        elif choice == "7":
            save_to_json(manager.expenses)
            print("Data saved. Goodbye!")
            break
