num1 = int(input("Enter the First Number :"))
num2 = int(input("Enter the Second Number :"))
num3 = int(input("Enter the Third Number :"))

if (num1 > num2 and num1 > num3):
    print("The Largest number is :", num1 )

elif (num2 > num1 and num2 > num3):
    print("The Largest number is :", num2 )

elif (num3 > num1 and num3 > num2):
    print("The Largest number is :", num3 )

else:
    print("The Largest number is :", max(num1, num2, num3))