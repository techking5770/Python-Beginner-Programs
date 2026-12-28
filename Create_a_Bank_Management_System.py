class Bank:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("\nAccount Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount!")
        elif amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount Withdrawn Successfully!")
        else:
            print("Insufficient Balance!")

    def check_balance(self):
        print("Your Current Balance:", self.balance)


# Creating Object

account = Bank("Amit", 1001, 5000)


# Main Menu

while True:

    print("\n====== BANK MANAGEMENT SYSTEM ======")
    print("1. Account Details")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        account.display_details()

    elif choice == "2":
        amount = float(input("Enter Deposit Amount: "))
        account.deposit(amount)

    elif choice == "3":
        amount = float(input("Enter Withdrawal Amount: "))
        account.withdraw(amount)

    elif choice == "4":
        account.check_balance()

    elif choice == "5":
        print("Thank You for Using Our Banking System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
