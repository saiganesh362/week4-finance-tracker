class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        expense.validate()
        self.expenses.append(expense)

    def remove_expense(self, index):
        if 0 <= index < len(self.expenses):
            del self.expenses[index]

    def search_expenses(self, keyword):
        return [e for e in self.expenses if keyword.lower() in e.description.lower()]
