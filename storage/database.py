import json

def load_accounts(filename="data/account.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_accounts(accounts, filename="data/account.json"):
    with open(filename, "w") as file:
        json.dump(accounts, file, indent=4)
