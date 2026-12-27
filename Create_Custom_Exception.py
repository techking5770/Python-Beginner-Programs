class MarksError(Exception):
    pass


try:
    marks = int(input("Enter Student Marks: "))

    if marks < 0 or marks > 100:
        raise MarksError("Marks must be between 0 and 100!")

    if marks < 35:
        raise MarksError("Student Failed! Minimum 35 Marks Required.")

    print("Congratulations! Student Passed.")

except ValueError:
    print("Invalid Input! Please Enter Numbers Only.")

except MarksError as e:
    print("Error:", e)
