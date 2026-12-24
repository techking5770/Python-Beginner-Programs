num = int(input("Enter a Number: "))
num = abs(num)
largest = 0

while num > 0:
    digit = num % 10

    if digit > largest:
        largest = digit

    num = num // 10

print("Largest Digit is:", largest)