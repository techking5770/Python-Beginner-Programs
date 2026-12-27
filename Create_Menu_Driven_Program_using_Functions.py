
def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def display_menu():
    print("\n===== MENU DRIVEN CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


while True:

    display_menu()

    choice = int(input("Enter Your Choice: "))

    if choice == 5:
        print("Thank You! Program Closed.")
        break

    elif choice in [1, 2, 3, 4]:

        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        if choice == 1:
            result = addition(num1, num2)

        elif choice == 2:
            result = subtraction(num1, num2)

        elif choice == 3:
            result = multiplication(num1, num2)

        elif choice == 4:
            result = division(num1, num2)

        print("Result:", result)

    else:
        print("Invalid Choice! Please Try Again.")
