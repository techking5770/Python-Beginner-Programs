accounts = {}

while True:

    print("\n===== BANK ACCOUNT SYSTEM =====")
    print("1. Create Account")
    print("2. Check Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. View All Accounts")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            print("Account Already Exists!")

        else:
            name = input("Enter Account Holder Name: ")
            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Invalid Balance!")

            else:
                accounts[account_number] = {
                    "name": name,
                    "balance": balance
                }

                print("Account Created Successfully!")

    elif choice == 2:

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            print("Account Holder:", accounts[account_number]["name"])
            print("Available Balance:", accounts[account_number]["balance"])

        else:
            print("Account Not Found!")

    elif choice == 3:

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            amount = float(input("Enter Deposit Amount: "))

            if amount > 0:
                accounts[account_number]["balance"] += amount
                print("Money Deposited Successfully!")

            else:
                print("Enter a Valid Amount!")

        else:
            print("Account Not Found!")

    elif choice == 4:

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            amount = float(input("Enter Withdrawal Amount: "))

            if amount <= 0:
                print("Enter a Valid Amount!")

            elif amount <= accounts[account_number]["balance"]:
                accounts[account_number]["balance"] -= amount
                print("Money Withdrawn Successfully!")

            else:
                print("Insufficient Balance!")

        else:
            print("Account Not Found!")

    elif choice == 5:

        print("\n===== ALL BANK ACCOUNTS =====")

        if len(accounts) == 0:
            print("No Accounts Found!")

        else:
            for account_number, details in accounts.items():

                print("\nAccount Number:", account_number)
                print("Account Holder:", details["name"])
                print("Balance:", details["balance"])

    elif choice == 6:

        print("Thank You for Using Our Bank!")
        break

    else:
        print("Invalid Choice! Please Try Again.")