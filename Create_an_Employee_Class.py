class Employee:

    def __init__(self, name, employee_id, department, salary):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)
        print("Salary:", self.salary)




employee1 = Employee("Amit", 101, "IT", 35000)
employee2 = Employee("Priya", 102, "HR", 40000)



print("Employee 1 Details:")
employee1.display_details()

print("\nEmployee 2 Details:")
employee2.display_details()
