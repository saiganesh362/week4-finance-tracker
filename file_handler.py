import json, csv
from finance_tracker.expense import Expense

def save_to_json(expenses, filename="data/expenses.json"):
    with open(filename, "w") as f:
        json.dump([e.__dict__ for e in expenses], f)

def load_from_json(filename="data/expenses.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return [Expense(**d) for d in data]
    except FileNotFoundError:
        return []

def export_to_csv(expenses, filename="data/exports/expenses.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Amount", "Category", "Description"])
        for e in expenses:
            writer.writerow([e.date, e.amount, e.category, e.description])
