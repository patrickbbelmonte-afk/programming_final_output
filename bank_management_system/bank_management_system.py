from abc import ABC, abstractmethod


# =========================
# ABSTRACTION + ENCAPSULATION
# =========================
class Account(ABC):
    def __init__(self, account_number, owner, balance=0):
        self.__account_number = account_number
        self.__owner = owner
        self.__balance = balance

    def get_account_number(self):
        return self.__account_number

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₱{amount:.2f}")
        else:
            print("Invalid amount!")

    def _deduct_balance(self, amount):
        self.__balance -= amount

    @abstractmethod
    def withdraw(self, amount):
        pass


# =========================
# INHERITANCE + POLYMORPHISM
# =========================
class SavingsAccount(Account):
    def withdraw(self, amount):
        if amount <= self.get_balance():
            self._deduct_balance(amount)
            print(f"Withdrew ₱{amount:.2f}")
        else:
            print("Insufficient balance!")


class CurrentAccount(Account):
    def withdraw(self, amount):
        overdraft_limit = 1000

        if amount <= self.get_balance() + overdraft_limit:
            self._deduct_balance(amount)
            print(f"Withdrew ₱{amount:.2f}")
        else:
            print("Overdraft limit exceeded!")


# =========================
# BANK CLASS
# =========================
class Bank:
    def __init__(self):
        self.accounts = []

    def create_savings_account(self):
        acc_no = input("Account Number: ")
        owner = input("Owner Name: ")
        balance = self.get_valid_amount("Initial Balance: ")

        account = SavingsAccount(acc_no, owner, balance)
        self.accounts.append(account)
        print("Savings Account Created!")

    def create_current_account(self):
        acc_no = input("Account Number: ")
        owner = input("Owner Name: ")
        balance = self.get_valid_amount("Initial Balance: ")

        account = CurrentAccount(acc_no, owner, balance)
        self.accounts.append(account)
        print("Current Account Created!")

    def get_valid_amount(self, prompt):
        while True:
            try:
                amount = float(input(prompt))
                if amount < 0:
                    print("Amount cannot be negative!")
                else:
                    return amount
            except ValueError:
                print("Please enter a valid number!")

    def find_account(self, acc_no):
        for account in self.accounts:
            if account.get_account_number() == acc_no:
                return account
        return None

    def deposit(self):
        acc_no = input("Enter Account Number: ")
        account = self.find_account(acc_no)

        if account:
            amount = self.get_valid_amount("Amount to Deposit: ")
            account.deposit(amount)
        else:
            print("Account not found!")

    def withdraw(self):
        acc_no = input("Enter Account Number: ")
        account = self.find_account(acc_no)

        if account:
            amount = self.get_valid_amount("Amount to Withdraw: ")
            account.withdraw(amount)
        else:
            print("Account not found!")

    def view_accounts(self):
        if not self.accounts:
            print("No accounts found.")
        else:
            print("\n=== ACCOUNT LIST ===")
            for account in self.accounts:
                print(
                    f"Type: {type(account).__name__} | "
                    f"Account No: {account.get_account_number()} | "
                    f"Owner: {account.get_owner()} | "
                    f"Balance: ₱{account.get_balance():.2f}"
                )


# =========================
# MAIN PROGRAM
# =========================
bank = Bank()

while True:
    print("\n=== BANK MANAGEMENT SYSTEM ===")
    print("1. Create Savings Account")
    print("2. Create Current Account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. View Accounts")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        bank.create_savings_account()

    elif choice == "2":
        bank.create_current_account()

    elif choice == "3":
        bank.deposit()

    elif choice == "4":
        bank.withdraw()

    elif choice == "5":
        bank.view_accounts()

    elif choice == "6":
        print("Thank you for using the Bank Management System!")
        break

    else:
        print("Invalid choice!")