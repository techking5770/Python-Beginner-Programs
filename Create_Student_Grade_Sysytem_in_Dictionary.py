students = {}

while True:

    print("\n===== STUDENT GRADE SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        name = input("Enter Student Name: ")
        marks = float(input("Enter Student Marks: "))

        if marks < 0 or marks > 100:
            print("Invalid Marks! Enter Marks Between 0 and 100.")

        elif name in students:
            print("Student Already Exists!")

        else:

            if marks >= 90:
                grade = "A+"
            elif marks >= 80:
                grade = "A"
            elif marks >= 70:
                grade = "B"
            elif marks >= 60:
                grade = "C"
            elif marks >= 50:
                grade = "D"
            else:
                grade = "F"

            students[name] = {
                "marks": marks,
                "grade": grade
            }

            print("Student Added Successfully!")

    elif choice == 2:

        print("\n===== STUDENT RESULTS =====")

        if len(students) == 0:
            print("No Student Records Found!")

        else:
            for name, details in students.items():

                print("\nName:", name)
                print("Marks:", details["marks"])
                print("Grade:", details["grade"])

    elif choice == 3:

        name = input("Enter Student Name: ")

        if name in students:

            print("\nStudent Found!")
            print("Name:", name)
            print("Marks:", students[name]["marks"])
            print("Grade:", students[name]["grade"])

        else:
            print("Student Not Found!")

    elif choice == 4:

        name = input("Enter Student Name to Delete: ")

        if name in students:
            del students[name]
            print("Student Deleted Successfully!")

        else:
            print("Student Not Found!")

    elif choice == 5:

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")