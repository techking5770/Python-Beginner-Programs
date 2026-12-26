dict1 = {
    "name": "Rahul",
    "age": 25,
    "city": "Pune"
}

dict2 = {
    "course": "Python",
    "marks": 90,
    "department": "IT"
}

merged_dict = {}

merged_dict.update(dict1)
merged_dict.update(dict2)

print("First Dictionary:", dict1)
print("Second Dictionary:", dict2)

print("\n===== MERGED DICTIONARY =====")
print(merged_dict)