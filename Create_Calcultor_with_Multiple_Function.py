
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


def modulus(a, b):
    if b == 0:
        return "Cannot find modulus with zero"
    return a % b


print("===== SIMPLE CALCULATOR =====")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")

choice = int(input("Enter Your Choice: "))

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

if choice == 1:
    result = addition(num1, num2)
    print("Addition:", result)

elif choice == 2:
    result = subtraction(num1, num2)
    print("Subtraction:", result)

elif choice == 3:
    result = multiplication(num1, num2)
    print("Multiplication:", result)

elif choice == 4:
    result = division(num1, num2)
    print("Division:", result)

elif choice == 5:
    result = modulus(num1, num2)
    print("Modulus:", result)

else:
    print("Invalid Choice!")
