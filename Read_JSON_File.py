import json

with open("data.json", "r") as file:
    data = json.load(file)

print(data)
print("Name:", data["name"])
print("Age:", data["age"])
print("Course:", data["course"])