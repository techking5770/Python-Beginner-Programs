year = int(input("Enter the Year :"))

if (year % 400 ==0):
    print("It is a Leap Year")

elif(year % 100 ==0):
    print("It is Not a Leap Year")

elif(year % 4 ==0):
    print("It is a Leap Year")

else :
    print("It is Not a Leap Year")