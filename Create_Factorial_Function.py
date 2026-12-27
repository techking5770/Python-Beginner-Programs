def factorial(num):

    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


number = int(input("Enter a Number: "))

if number < 0:
    print("Factorial is Not Defined for Negative Numbers")

else:
    result = factorial(number)
    print("Factorial:", result)