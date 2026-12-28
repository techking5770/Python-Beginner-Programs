class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):

    def __init__(self, name, age, course, roll_number):
        super().__init__(name, age)
        self.course = course
        self.roll_number = roll_number

    def display_student(self):
        self.display_person()
        print("Course:", self.course)
        print("Roll Number:", self.roll_number)


# Creating Object

student1 = Student("Amit", 21, "Python", 101)

# Displaying Details

print("Student Details:")
student1.display_student()
