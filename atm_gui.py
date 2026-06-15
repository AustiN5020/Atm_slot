import tkinter as tk
from tkinter import messagebox


class ATM:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def get_balance(self):
        return self.balance


class ATMApp:
    def __init__(self, root):
        self.root = root
        self.atm = ATM()
        self.history = []

        self.root.title("Secure ATM")
        self.root.geometry("420x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#0f172a")

        self.title_label = tk.Label(
            root,
            text="ATM DASHBOARD",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#0f172a"
        )
        self.title_label.pack(pady=15)

        self.balance_label = tk.Label(
            root,
            text="Balance: $0.00",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#0f172a"
        )
        self.balance_label.pack(pady=20)

        self.amount_entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center",
            bg="#1e293b",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.amount_entry.pack(pady=10, ipady=8)

        self.deposit_button = tk.Button(
            root,
            text="DEPOSIT",
            font=("Arial", 12, "bold"),
            bg="#16a34a",
            fg="white",
            width=18,
            command=self.deposit_money
        )
        self.deposit_button.pack(pady=8)

        self.withdraw_button = tk.Button(
            root,
            text="WITHDRAW",
            font=("Arial", 12, "bold"),
            bg="#dc2626",
            fg="white",
            width=18,
            command=self.withdraw_money
        )
        self.withdraw_button.pack(pady=8)

        self.clear_button = tk.Button(
            root,
            text="CLEAR",
            font=("Arial", 10, "bold"),
            bg="#334155",
            fg="white",
            width=18,
            command=self.clear_input
        )
        self.clear_button.pack(pady=8)

        self.history_label = tk.Label(
            root,
            text="TRANSACTION HISTORY",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#0f172a"
        )
        self.history_label.pack(pady=10)

        self.history_box = tk.Listbox(
            root,
            width=40,
            height=8,
            bg="#1e293b",
            fg="white",
            font=("Arial", 10)
        )
        self.history_box.pack(pady=5)

    def deposit_money(self):
        try:
            amount = float(self.amount_entry.get())

            if amount <= 0:
                raise ValueError

            self.atm.deposit(amount)

            self.update_balance()

            self.history.append(f"Deposited ${amount:.2f}")
            self.history_box.insert(tk.END, f"Deposited ${amount:.2f}")

            self.amount_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                f"${amount:.2f} deposited successfully."
            )

        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount.")

    def withdraw_money(self):
        try:
            amount = float(self.amount_entry.get())

            if amount <= 0:
                raise ValueError

            if amount > self.atm.get_balance():
                messagebox.showerror("Error", "Insufficient funds.")
                return

            self.atm.withdraw(amount)

            self.update_balance()

            self.history.append(f"Withdrew ${amount:.2f}")
            self.history_box.insert(tk.END, f"Withdrew ${amount:.2f}")

            self.amount_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                f"${amount:.2f} withdrawn successfully."
            )

        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount.")

    def clear_input(self):
        self.amount_entry.delete(0, tk.END)

    def update_balance(self):
        self.balance_label.config(
            text=f"Balance: ${self.atm.get_balance():.2f}"
        )


root = tk.Tk()
app = ATMApp(root)
root.mainloop()