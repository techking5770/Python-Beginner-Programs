class BankAccount:

    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Account Balance:", self.balance)

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount Deposited Successfully!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount Withdrawn Successfully!")
        else:
            print("Insufficient Balance!")

    def check_balance(self):
        print("Current Balance:", self.balance)


account1 = BankAccount("Amit", 1001, 5000)
account2 = BankAccount("Priya", 1002, 8000)



print("Account 1 Details:")
account1.display_details()

account1.deposit(2000)
account1.withdraw(1000)
account1.check_balance()

print("\nAccount 2 Details:")
account2.display_details()
