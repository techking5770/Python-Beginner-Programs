def prime_checker(num):

    if num <= 1:
        return "Not a Prime Number"

    for i in range(2, num):

        if num % i == 0:
            return "Not a Prime Number"

    return "Prime Number"


number = int(input("Enter a Number: "))

result = prime_checker(number)

print(result)