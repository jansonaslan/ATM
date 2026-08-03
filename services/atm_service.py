from models.account import Account
from models.transaction import Transaction
from storage.database import load_accounts, save_accounts

class ATMService:
    def __init__(self):
        self.account = {}
        self.current_user = None
        self.transactions = []
        self.load_all_accounts()

    def load_all_accounts(self):
        data = load_accounts()
        for name, info in data.items():
            acc = Account(info["pin"], info["balance"])
            acc.name = name
            self.account[name] = acc

    def register(self, name, pin):
        if name in self.account:
            return "Username already taken"
        self.account[name] = Account(pin, 0)
        self.account[name].name = name
        return f"Account {name} created"

    def login(self, name, pin):
        if name not in self.account:
            return "Account not found!"
        if self.account[name].pin !=pin:
            return "Wrong PIN!"
        self.current_user = name
        self.transactions = []
        return f"Welcome back, {name}!"

    def deposit(self, amount):
        account = self.account[self.current_user]
        result = account.deposit(amount)
        self.transactions.append(Transaction("Deposit", amount, account.balance))
        return result

    def withdraw(self, amount):
        account = self.account[self.current_user]
        result = account.withdraw(amount)
        self.transactions.append(Transaction("Withdraw", amount, account.balance))
        return result

    def check_balance(self):
        account = self.account[self.current_user]
        return f"Balance: ${account.balance}"

    def show_transactions(self):
        if not self.transactions:
            return "No transactions yet."
        return "\n".join(str(t) for t in self.transactions)

    def save(self):
        data = {}
        for name, acc in self.account.items():
            data[name] = {"pin": acc.pin, "balance": acc.balance}
        save_accounts(data)