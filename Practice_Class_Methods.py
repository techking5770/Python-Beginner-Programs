class Student:

    school_name = "ABC Public School"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("School Name:", self.school_name)

    @classmethod
    def change_school(cls, new_school):
        cls.school_name = new_school


# Creating Objects

student1 = Student("Amit", 21)
student2 = Student("Priya", 22)


# Displaying Original Details

print("Before Changing School:")
student1.display_details()
student2.display_details()


# Calling Class Method

Student.change_school("XYZ Public School")


# Displaying Updated Details

print("\nAfter Changing School:")
student1.display_details()
student2.display_details()
