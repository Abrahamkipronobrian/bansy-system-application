class BankAccount:

    
    def __init__(self, account_number, date_of_opening, customer_name, balance=0):
        self.account_number = account_number
        self.balance = balance
        self.date_of_opening = date_of_opening
        self.customer_name = customer_name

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
        print("Customer Name:", self.customer_name)
        print("Account Number:", self.account_number)
        print("Date of Opening:", self.date_of_opening)
        print("Balance:", self.balance)



customer_name = input("Enter customer name: ")
account_number = input("Enter account number: ")
date_of_opening = input("Enter date of opening account: ")


account1 = BankAccount(account_number, date_of_opening, customer_name)


amount = float(input("Enter amount to deposit: "))
print("Deposited:", account1.deposit(amount))

amount = float(input("Enter amount to withdraw: "))
print("Withdraw:", account1.withdraw(amount))

account1.check_balance()
account1.customer_details()
