
def factorial(num):

    if num == 0 or num == 1:
        return 1

    else:
        return num * factorial(num - 1)


number = int(input("Enter a Number: "))

if number < 0:
    print("Factorial is Not Defined for Negative Numbers")

else:
    result = factorial(number)
    print("Factorial:", result)
