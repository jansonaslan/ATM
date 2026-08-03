from storage.mysql_db import (
    account_exists,
    add_transaction,
    create_account,
    get_account,
    get_transactions,
    update_balance,
)
from utils.currency import format_rupiah


class ATMService:
    def __init__(self):
        self.current_user = None

    def register(self, name, pin):
        if account_exists(name):
            return "Username already taken"
        create_account(name, pin)
        return f"Account {name} created"

    def login(self, name, pin):
        account = get_account(name)
        if account is None:
            return "Account not found!"
        if account["pin"] != pin:
            return "Wrong PIN!"
        self.current_user = name
        return f"Welcome back, {name}!"

    def deposit(self, amount):
        account = get_account(self.current_user)
        new_balance = account["balance"] + amount
        update_balance(self.current_user, new_balance)
        add_transaction(self.current_user, "Deposit", amount, new_balance)
        return f"Deposited {format_rupiah(amount)}. New balance: {format_rupiah(new_balance)}"

    def withdraw(self, amount):
        account = get_account(self.current_user)
        if amount > account["balance"]:
            return "Insufficient funds!"
        new_balance = account["balance"] - amount
        update_balance(self.current_user, new_balance)
        add_transaction(self.current_user, "Withdraw", amount, new_balance)
        return f"Withdrew {format_rupiah(amount)}. New balance: {format_rupiah(new_balance)}"

    def check_balance(self):
        account = get_account(self.current_user)
        return f"Balance: {format_rupiah(account['balance'])}"

    def get_transactions(self):
        return get_transactions(self.current_user)

    def show_transactions(self):
        txns = self.get_transactions()
        if not txns:
            return "No transactions yet."
        return "\n".join(
            f"{t['type']}: {format_rupiah(t['amount'])} | Balance: {format_rupiah(t['balance_after'])}"
            for t in txns
        )