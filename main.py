from random import choice

from services.atm_service import ATMService
from utils.validator import validate_pin

atm = ATMService()

while True:
    print("==== ATM MENU ====")
    print("1. Login")
    print("2. Register")
    print("3. Exit")
    print("Choose : ")

    if choice == "1":
        name = input("Name: ")
        pin = input("Pin: ")
        if not validate_pin(pin):
            print("pin harus 4 digit")
            continue
        msg = atm.login(name, pin)
        print(msg)
        if"welcome" in msg:
            while True:
                print("==== Account Menu ====")
                print("1. Cash")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. History")
                print("5. Logout")
                sub = input("Choose : ")

                if sub == "1":
                    amount = float(input("Amount : $"))
                    print(atm.deposit(amount))
                elif sub == "2":
                    amount = float(input("Amount : $"))
                    print(atm.withdraw(amount))
                elif sub == "3":
                    print(atm.check_balance())
                elif sub == "4":
                    print(atm.show_transactions())
                elif sub == "5":
                    print("Logged out. Data saved.")
                    break
    elif choice == "2":
        name = input("Choose a username: ")
        pin = input("Choose a 4-digit PIN: ")
        if not validate_pin(pin):
            print("Pin must be 4 digits")
            continue
        msg = atm.register(name, pin)
        print(msg)

    elif choice == "3":
        atm.save()
        print("Goodbye!")
        break