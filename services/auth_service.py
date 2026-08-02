def login(account, entered_pin):
    if account["pin"] == entered_pin:
        return True
    else:
        return False
#it's if/elif/else