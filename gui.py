import tkinter as tk
from tkinter import messagebox

from services.atm_service import ATMService
from utils.validator import validate_pin


class ATMApp:
    def __init__(self, root):
        self.root = root
        self.atm = ATMService()
        self.current_action = None

        self.root.title("ATM")
        self.root.geometry("400x400")

        self.login_frame = tk.Frame(root)
        self.menu_frame = tk.Frame(root)
        self.amount_frame = tk.Frame(root)

        self.build_login()
        self.build_menu()
        self.build_amount()
        self.show_frame(self.login_frame)

    def show_frame(self, frame):
        for f in (self.login_frame, self.menu_frame, self.amount_frame):
            f.pack_forget()
        frame.pack(expand=True)

    def build_login(self):
        tk.Label(self.login_frame, text="WELCOME", font=("Arial", 20)).pack(pady=20)

        tk.Label(self.login_frame, text="Username").pack()
        self.name_entry = tk.Entry(self.login_frame)
        self.name_entry.pack(pady=5)

        tk.Label(self.login_frame, text="PIN (4 digits)").pack()
        self.pin_entry = tk.Entry(self.login_frame, show="*")
        self.pin_entry.pack(pady=5)

        tk.Button(self.login_frame, text="Login", width=15, command=self.login).pack(pady=10)
        tk.Button(self.login_frame, text="Register", width=15, command=self.register).pack()

    def build_menu(self):
        tk.Label(self.menu_frame, text="ATM MENU", font=("Arial", 20)).pack(pady=20)
        self.status_label = tk.Label(self.menu_frame, text="", font=("Arial", 11))
        self.status_label.pack(pady=5)

        tk.Button(self.menu_frame, text="1. Deposit", width=15, command=lambda: self.ask_amount("deposit")).pack(pady=5)
        tk.Button(self.menu_frame, text="2. Withdraw", width=15, command=lambda: self.ask_amount("withdraw")).pack(pady=5)
        tk.Button(self.menu_frame, text="3. Check Balance", width=15, command=self.check_balance).pack(pady=5)
        tk.Button(self.menu_frame, text="4. History", width=15, command=self.show_history).pack(pady=5)
        tk.Button(self.menu_frame, text="5. Logout", width=15, command=self.logout).pack(pady=10)

    def build_amount(self):
        tk.Label(self.amount_frame, text="Enter Amount", font=("Arial", 18)).pack(pady=20)
        self.amount_entry = tk.Entry(self.amount_frame)
        self.amount_entry.pack(pady=5)
        tk.Button(self.amount_frame, text="Submit", width=15, command=self.submit_amount).pack(pady=5)
        tk.Button(self.amount_frame, text="Back", width=15, command=lambda: self.show_frame(self.menu_frame)).pack()

    def login(self):
        name = self.name_entry.get()
        pin = self.pin_entry.get()
        if not validate_pin(pin):
            messagebox.showerror("Error", "PIN must be 4 digits")
            return
        msg = self.atm.login(name, pin)
        if "Welcome" in msg:
            self.show_frame(self.menu_frame)
            self.status_label.config(text=msg)
        else:
            messagebox.showerror("Error", msg)

    def register(self):
        name = self.name_entry.get()
        pin = self.pin_entry.get()
        if not validate_pin(pin):
            messagebox.showerror("Error", "PIN must be 4 digits")
            return
        msg = self.atm.register(name, pin)
        messagebox.showinfo("Register", msg)
        self.name_entry.delete(0, tk.END)
        self.pin_entry.delete(0, tk.END)

    def ask_amount(self, action):
        self.current_action = action
        self.show_frame(self.amount_frame)

    def submit_amount(self):
        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
            return
        if self.current_action == "deposit":
            msg = self.atm.deposit(amount)
        else:
            msg = self.atm.withdraw(amount)
        messagebox.showinfo("Result", msg)
        self.amount_entry.delete(0, tk.END)
        self.show_frame(self.menu_frame)

    def check_balance(self):
        messagebox.showinfo("Balance", self.atm.check_balance())

    def show_history(self):
        messagebox.showinfo("History", self.atm.show_transactions())

    def logout(self):
        self.atm.save()
        messagebox.showinfo("Logout", "Logged out. Data saved.")
        self.show_frame(self.login_frame)


if __name__ == "__main__":
    root = tk.Tk()
    app = ATMApp(root)
    root.mainloop()
