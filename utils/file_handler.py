import json
import os

from models.expense import Expense

DATA_DIR = "data"
FILE_PATH =os.path.join(DATA_DIR, "expenses.json")

def save_expenses(expenses):
    os.makedirs(DATA_DIR, exist_ok=True)

    expenses_data = []
    for expense in expenses:
        expense_data = {
            "id": expense.id,
            "title": expense.title,
            "amount": expense.amount,
            "category": expense.category,
            "date": expense.date,
            "description": expense.description
        }
        expenses_data.append(expense_data)

    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(expenses_data, f, indent=4, ensure_ascii=False)

def load_expenses():

    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r", encoding="utf-8") as f:
        expenses_data = json.load(f)

    expenses = []
    for data in expenses_data:
        expense = Expense(
            expense_id=data["id"],
            title=data["title"],
            amount=data["amount"],
            category=data["category"],
            date=data["date"],
            description=data["description"]
        )
        expenses.append(expense)

    return expenses