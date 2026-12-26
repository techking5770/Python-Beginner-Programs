student = {
    "name": "Rahul",
    "age": 21,
    "course": "Python",
    "marks": 85
}

print("===== STUDENT DICTIONARY =====")

# Display the dictionary
print(student)

# Access dictionary values
print("\nStudent Name:", student["name"])
print("Student Age:", student["age"])
print("Student Course:", student["course"])
print("Student Marks:", student["marks"])

# Add a new key-value pair
student["city"] = "Pune"

# Update an existing value
student["marks"] = 90

# Display all keys
print("\nDictionary Keys:", student.keys())

# Display all values
print("Dictionary Values:", student.values())

# Display all key-value pairs
print("\n===== ALL STUDENT DETAILS =====")

for key, value in student.items():
    print(key, ":", value)

# Delete a key-value pair
del student["age"]

print("\nAfter Deleting Age:")
print(student)

# Check whether a key exists
if "course" in student:
    print("\nCourse Key Exists!")

# Count dictionary items
print("Total Items:", len(student))