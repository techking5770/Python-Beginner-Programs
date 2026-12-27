
while True:

    print("\n====== STUDENT RECORD SYSTEM ======")
    print("1. Add Student Record")
    print("2. View Student Records")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        name = input("Enter Student Name: ")
        roll_no = input("Enter Roll Number: ")
        marks = input("Enter Student Marks: ")

        with open("students.txt", "a") as file:
            file.write("Name: " + name + "\n")
            file.write("Roll Number: " + roll_no + "\n")
            file.write("Marks: " + marks + "\n")
            file.write("----------------------\n")

        print("Student Record Saved Successfully!")

    elif choice == "2":

        try:
            with open("students.txt", "r") as file:
                content = file.read()

                if content:
                    print("\n====== STUDENT RECORDS ======")
                    print(content)
                else:
                    print("No Student Records Found!")

        except FileNotFoundError:
            print("Student File Not Found!")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
