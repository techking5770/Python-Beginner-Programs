balance = 10000

while True:
    print("\n========== ATM MENU ==========")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        print("Your Current Balance is:", balance)

    elif choice == 2:
        amount = float(input("Enter Deposit Amount: "))

        if amount > 0:
            balance += amount
            print("Money Deposited Successfully!")
            print("Updated Balance:", balance)
        else:
            print("Invalid Deposit Amount!")

    elif choice == 3:
        amount = float(input("Enter Withdrawal Amount: "))

        if amount <= 0:
            print("Invalid Withdrawal Amount!")
        elif amount <= balance:
            balance -= amount
            print("Please Collect Your Cash.")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance!")

    elif choice == 4:
        print("Thank You for Using Our ATM!")
        break

    else:
        print("Invalid Choice! Please Try Again.")