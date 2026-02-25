import random
import string
from datetime import datetime

class BankAccount:

    # Store all accounts
    accounts = {}

    def __init__(self, customer_name, password, balance=0):
        self.account_number = self.generate_account_number()
        self.customer_name = customer_name
        self.date_of_opening = datetime.now().strftime("%d-%m-%Y")
        self.password = password
        self.balance = balance

        # Save account using customer name as key
        BankAccount.accounts[self.customer_name] = self

    def generate_account_number(self):
        """Generate unique 8-character alphanumeric account number"""
        while True:
            acc_no = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            if acc_no not in [a.account_number for a in BankAccount.accounts.values()]:
                return acc_no

    def deposit(self, amount):
        self.balance += amount
        return amount

    def withdraw(self, amount):
        if self.balance < amount:
            return "Insufficient balance"
        else:
            self.balance -= amount
            return amount

    def check_balance(self):
        print("Current Balance:", self.balance)

    def customer_details(self):
        print("\n--- Customer Details ---")
        print("Customer Name:", self.customer_name)
        print("Account Number:", self.account_number)
        print("Date of Opening:", self.date_of_opening)
        print("Balance:", self.balance)


# -------- BANK SYSTEM FUNCTIONS --------
def register_new_user():
    print("\n--- Registration ---")
    name = input("Enter customer name: ")
    password = input("Create password: ")
    account = BankAccount(name, password)
    print("\nAccount created successfully!")
    print("Your Account Number:", account.account_number)
    print("Opening Date:", account.date_of_opening)
    return account


def login_existing_user():
    print("\n--- Login ---")
    name = input("Enter customer name: ")
    password = input("Enter password: ")

    account = BankAccount.accounts.get(name)

    if account and account.password == password:
        print("Login successful!")
        return account
    else:
        print("Name or password not found. Redirecting to registration...")
        return register_new_user()


# -------- MAIN PROGRAM --------
user_type = input("Are you a NEW or EXISTING customer? ").lower()

if user_type == "new":
    account = register_new_user()
elif user_type == "existing":
    account = login_existing_user()
else:
    print("Invalid option")
    exit()

# -------- MENU LOOP --------
while True:
    print("\n--- BANK MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Customer Details")
    print("5. Exit")

    choice = input("Select an option (1-5): ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        print("Deposited:", account.deposit(amount))
    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        print("Withdraw:", account.withdraw(amount))
    elif choice == "3":
        account.check_balance()
    elif choice == "4":
        account.customer_details()
    elif choice == "5":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid option, please choose 1-5.")
