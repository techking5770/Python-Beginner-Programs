
while True:

    print("\n====== NUMBER CHECKER ======")
    print("1. Add Two Numbers")
    print("2. Check Even or Odd")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        try:
            num1 = int(input("Enter First Number: "))
            num2 = int(input("Enter Second Number: "))

            result = num1 + num2

            print("Addition:", result)

        except ValueError:
            print("Invalid Input! Please Enter Numbers Only.")

    elif choice == "2":

        try:
            num = int(input("Enter a Number: "))

            if num % 2 == 0:
                print("Even Number")
            else:
                print("Odd Number")

        except ValueError:
            print("Invalid Input! Please Enter a Valid Number.")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Select 1, 2 or 3.")
