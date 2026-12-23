num1 = int(input("Enter a First Number :"))
num2 = int(input("Enter a Second Number :"))
operator = input("Enter Operator (+, -, *, /) : ")

if (operator == "+"):
    print("The Addition is :", num1 + num2)

elif (operator == "-"):
    print("The Subtraction is :", num1 - num2)

elif (operator == "*"):
    print("The Multiplication is :", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Division is :", num1 / num2)
    else:
        print("Cannot Divide by Zero")

else:
    print("Invalid Operator")
