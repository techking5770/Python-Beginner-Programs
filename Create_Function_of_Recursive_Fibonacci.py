
def fibonacci(num):

    if num == 0:
        return 0

    elif num == 1:
        return 1

    else:
        return fibonacci(num - 1) + fibonacci(num - 2)


terms = int(input("Enter Number of Terms: "))

if terms <= 0:
    print("Please Enter a Positive Number!")

else:
    print("Fibonacci Series:")

    for i in range(terms):
        print(fibonacci(i), end=" ")
