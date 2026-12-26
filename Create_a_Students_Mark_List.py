print("===== STUDENT MARK LIST =====")

name = input("Enter Student Name: ")

english = float(input("Enter English Marks: "))
maths = float(input("Enter Maths Marks: "))
science = float(input("Enter Science Marks: "))
computer = float(input("Enter Computer Marks: "))
history = float(input("Enter History Marks: "))

total = english + maths + science + computer + history

percentage = total / 5

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("\n===== STUDENT RESULT =====")
print("Student Name :", name)
print("--------------------------")
print("English      :", english)
print("Maths        :", maths)
print("Science      :", science)
print("Computer     :", computer)
print("History      :", history)
print("--------------------------")
print("Total Marks  :", total, "/ 500")
print("Percentage   :", percentage, "%")
print("Grade        :", grade)