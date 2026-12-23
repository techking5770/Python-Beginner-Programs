weight = float(input("Enter Your Weight in KG : "))

height = float(input("Enter Your Height in Meters : "))

bmi = weight / (height ** 2)

print("Your BMI is :", round(bmi, 2))

if (bmi < 18.5):
    print("You are Underweight")

elif (bmi < 25):
    print("You have Normal Weight")

elif (bmi < 30):
    print("You are Overweight")

else:
    print("You are Obese")
