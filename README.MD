#  Finance Tracker

A simple, modular **Expense Management Application** built in Python.  
This project helps you record, search, and analyze expenses with JSON/CSV storage and reporting features.

---

##  Project Structure
week4-finance-tracker/
│
├── finance_tracker/
│   ├── __init__.py
│   ├── main.py
│   ├── expense.py
│   ├── expense_manager.py
│   ├── file_handler.py
│   ├── reports.py
│   └── utils.py
│
├── data/
│   ├── expenses.json
│   ├── backup/
│   └── exports/
│
├── tests/
│   ├── test_expense.py
│   ├── test_file_handler.py
│   └── test_reports.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── run.py

---

##  Features
- Add, view, search, and remove expenses
- Save/load data in **JSON**
- Export expenses to **CSV**
- Monthly summary reports
- Category-wise breakdown
- Simple text-based menu system
- Extendable for advanced features (budgets, recurring expenses, predictions)

---

##  Installation
1. Clone the repository:
   git clone https://github.com/your-username/week4-finance-tracker.git
   cd week4-finance-tracker

2. (Optional) Create a virtual environment:
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows

3. Install dependencies:
   pip install -r requirements.txt

---

##  Usage
Run the application:
   python run.py

You’ll see a menu like:
--- Finance Tracker ---
1. Add Expense
2. View Expenses
3. Search Expenses
4. Monthly Summary
5. Category Breakdown
6. Export to CSV
7. Save & Exit

---

##  Testing
Run unit tests with **pytest**:
   pytest tests/

---

##  Example
Adding an expense:
Date (YYYY-MM-DD): 2026-06-04
Amount: 250
Category: Food
Description: Dinner with friends

Viewing expenses:
0 2026-06-04 250 Food Dinner with friends

---

## 📖Future Enhancements
- Budget setting and tracking
- Recurring expenses
- Expense prediction using history
- Export to Excel/PDF
- GUI or web interface

---

##  Author
- **Sai** — Data Science & AI student, building practical projects for career growth.

---

## 📜License
This project is licensed under the MIT License.
