employee = {}

employee["Employee ID"] = 101
employee["Name"] = "Rahul"
employee["Age"] = 25
employee["Department"] = "IT"
employee["Salary"] = 35000
employee["City"] = "Pune"

print("===== EMPLOYEE INFORMATION =====")

for key, value in employee.items():
    print(key, ":", value)