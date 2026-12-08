# For now, this class only stores information about each expense.
class Expense:

    def __init__(
        self,
        expense_id,
        title,
        amount,
        category,
        date,
        description
    ):
        self.id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description