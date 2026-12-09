from models.expense import Expense

class ExpenseManager:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        expense.validate()
        self.expenses.append(expense)
        return True

    def view_expenses(self):
        for expense in self.expenses:
            print(expense.id, expense.title, expense.amount)

    def find_expense(self, expense_id):
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None

    def delete_expense(self, expense_id):
        expense = self.find_expense(expense_id)
        if expense is not None:
            self.expenses.remove(expense)
            return True
        return False

    def update_expense(self, expense_id, **kwargs):

        allowed_fields = {
            "title",
            "amount",
            "category",
            "date",
            "description"
        }

        if not set(kwargs.keys()).issubset(allowed_fields):
            return False

        expense = self.find_expense(expense_id)
        if expense is None:
            return False

        current_values = {
            "expense_id": expense.id,
            "title": expense.title,
            "amount": expense.amount,
            "category": expense.category,
            "date": expense.date,
            "description": expense.description
        }

        new_values = current_values.copy()
        new_values.update(kwargs)

        temp_expense = Expense(**new_values)
        temp_expense.validate()

        for field, value in kwargs.items():
            setattr(expense, field, value)

        return True

    def get_total_expenses(self):
        return sum(expense.amount for expense in self.expenses)

    def get_category_totals(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            if category in totals:
                totals[category] += expense.amount
            else:
                totals[category] = expense.amount

        return totals