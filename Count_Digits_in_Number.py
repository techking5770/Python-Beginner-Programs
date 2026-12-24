num = int(input("Enter a Numbers:"))
count = 0

while num > 0:
    num = num // 10
    count += 1

print("Total Number of Digits:", count)