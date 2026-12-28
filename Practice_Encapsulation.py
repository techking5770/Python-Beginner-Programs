class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance = self.__balance - amount
            print("Amount Withdrawn Successfully!")
        else:
            print("Insufficient Balance or Invalid Amount!")

    def check_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.__balance)


# Creating Object

account1 = BankAccount("Amit", 5000)

# Performing Operations

account1.check_balance()

account1.deposit(2000)

account1.withdraw(1000)

account1.check_balance()
