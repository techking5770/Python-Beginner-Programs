students = {
    "Rahul": 85,
    "Priya": 95,
    "Amit": 78,
    "Sneha": 92,
    "Rohan": 88
}

highest_value = 0
highest_key = ""

for key, value in students.items():

    if value > highest_value:
        highest_value = value
        highest_key = key

print("===== HIGHEST VALUE =====")
print("Student Name:", highest_key)
print("Highest Marks:", highest_value)