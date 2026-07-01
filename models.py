# models.py
class Transaction:
    def __init__(self, description, amount, category):
        self.description = description
        self.amount = amount
        self.category = category

    def __str__(self):
        # This makes it easy to print the object
        return f"{self.category}: {self.description} - £{self.amount}"
        