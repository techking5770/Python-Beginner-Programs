def fibonacci(num):

    a = 0
    b = 1

    for i in range(num):

        print(a, end=" ")

        c = a + b

        a = b
        b = c


terms = int(input("Enter Number of Terms: "))

if terms <= 0:
    print("Please Enter a Positive Number!")

else:
    fibonacci(terms)