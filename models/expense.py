# For now, this class only stores information about each expense.

import math

from datetime import datetime
class Expense:

    def __init__(
        self,
        expense_id,
        title,
        amount,
        category,
        date,
        description=""
    ):
        self.id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

    def validate(self):
        if not self.title or not str(self.title).strip():
            raise ValueError("The title cannot be empty.")

        if isinstance(self.amount, bool) or not isinstance(self.amount, (int, float)):
            raise ValueError("The amount must be a number.")
        if not math.isfinite(self.amount):
            raise ValueError("The amount cannot be NaN or infinity.")
        if self.amount <= 0:
            raise ValueError("The amount must be greater than zero.")

        if not self.category or not str(self.category).strip():
            raise ValueError("The category cannot be empty.")

        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError("The date must be in YYYY-MM-DD format and valid.")

        return True