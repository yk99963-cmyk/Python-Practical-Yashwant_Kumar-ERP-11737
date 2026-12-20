# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0   # percent

    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no          # protected
        self.holder = holder
        self.__balance = balance       # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", balance)

    @property
    def balance(self):
        return self.__balance

    @property
    def acc_no(self):
        return self._acc_no

    def _log(self, kind, amount):
        self.history.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} | {kind:<12} | {amount:.2f} | Bal: {self.__balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:      # overdraft protection
            raise ValueError("Insufficient funds (overdraft not allowed)")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self._log(f"TRANSFER>{other.acc_no}", amount)

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    def __str__(self):
        return f"[{self._acc_no}] {self.holder} - Balance: {self.__balance:.2f}"


accounts = {}


def get_acc(prompt="Account number: "):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError("Account not found")
    return accounts[no]


while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Set interest rate 7.Add interest 8.List 0.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            no = input("New 6-digit account number: ").strip()
            if not BankAccount.validate_acc_no(no):
                print("Invalid account number (need 6 digits).")
            elif no in accounts:
                print("Account already exists.")
            else:
                accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")))
                print("Account created.")
        elif ch == "2":
            get_acc().deposit(float(input("Amount: ")))
        elif ch == "3":
            get_acc().withdraw(float(input("Amount: ")))
        elif ch == "4":
            src = get_acc("From account: ")
            dst = get_acc("To account: ")
            src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            acc = get_acc()
            print(acc)
            print(*acc.history, sep="\n")
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
        elif ch == "7":
            get_acc().add_interest()
        elif ch == "8":
            print(*accounts.values(), sep="\n")
            print("Total accounts:", BankAccount.total_accounts, "| Rate:", BankAccount.interest_rate, "%")
        elif ch == "0":
            break
        else:
            print("Invalid choice")
    except (ValueError, KeyError) as e:
        print("Error:", e)
