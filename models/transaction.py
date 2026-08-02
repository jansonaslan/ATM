class Transaction:
    def __init__(self, type, amount, balance_after):
        self.type = type
        self.amount = amount
        self.balance_after = balance_after

    def __str__(self):
        return f"{self.type}: ${self.amount} | Balance: ${self.balance_after}"
