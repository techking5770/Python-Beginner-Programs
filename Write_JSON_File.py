import json

data = {
    "name": "Sagar",
    "age": 25,
    "course": "Python"
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

print("JSON file created successfully!")