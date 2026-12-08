# Temporary test for the Expense class
from models.expense import Expense
from services.expense_manager import ExpenseManager
import utils.file_handler as file_handler

def main():

    manager = ExpenseManager()

    manager.add_expense(Expense(
        expense_id=1,
        title="Internet Bill",
        amount=50.0,
        category="Utilities",
        date="2026-01-05",
        description="Monthly"
    ))
    manager.add_expense(Expense(
        expense_id=2,
        title="Groceries",
        amount=120.5,
        category="Food",
        date="2026-01-16",
        description="Weekly shopping"
    ))
    manager.add_expense(Expense(
        expense_id=3,
        title="Bus Ticket",
        amount=2.5,
        category="Transport",
        date="2026-01-17",
        description="Daily Cost"
    ))

    result = manager.update_expense(
        3,
        title="Updated Bus Ticket",
        amount="5.0"
    )

    print("Update successful:", result)

    updated_expense = manager.find_expense(3)

    if updated_expense is not None:
        print(updated_expense.title)
        print(updated_expense.amount)

    result = manager.update_expense(99, title="Unknown Expense")

    print("Invalid ID test:", result)

    file_handler.save_expenses(manager.expenses)

    loaded_expenses = file_handler.load_expenses()

    print("--- Recovered costs ---")
    for expense in loaded_expenses:
        print(f"{expense.title}: {expense.amount}")

    print("\n--- Checking the data type ---")
    print("isinstance check:", isinstance(loaded_expenses[0], Expense))

if __name__ == "__main__":
    main()