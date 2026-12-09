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
    manager.add_expense(Expense(
        expense_id=4,
        title="Restaurant",
        amount=30.0,
        category="Food",
        date="2026-01-20",
        description="Dinner"
    ))

    expense = Expense(
        expense_id=10,
        title="",
        amount=50,
        category="Food",
        date="2026-01-05"
    )

    try:
        expense.validate()
        print("Expense is valid.")
    except ValueError as error:
        print("Validation Error:", error)

    test_amounts = [
        True,
        float("nan"),
        float("inf"),
        -50
    ]

    for amount in test_amounts:
        test_expense = Expense(
            expense_id=100,
            title="Validation Test",
            amount=amount,
            category="Testing",
            date="2026-12-09"
        )

        try:
            test_expense.validate()
            print(f"Amount {amount}: Valid")
        except ValueError as error:
            print(f"Amount {amount}: Invalid - {error}")

    result = manager.update_expense(3, title="Updated Bus Ticket", amount=5.0)
    print("Update successful:", result)

    result = manager.update_expense(3, unknown_field="test")
    print(result)

    try:
        manager.update_expense(3, amount=-10)
    except ValueError as error:
        print("Validation Error:", error)

    updated_expense = manager.find_expense(3)
    print("Amount after failed update:", updated_expense.amount)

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

    print("\n--- Category Report ---")

    category_totals = manager.get_category_totals()

    for category, total in category_totals.items():
        print(f"{category}: {total}")


if __name__ == "__main__":
    main()