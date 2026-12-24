num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

lcm = max(num1, num2)

while True:
    if lcm % num1 == 0 and lcm % num2 == 0:
        break

    lcm += 1

print("LCM is:", lcm)