import json

contacts = []

# Add Contact
name = input("Enter Name: ")
phone = input("Enter Phone Number: ")

contact = {
    "name": name,
    "phone": phone
}

contacts.append(contact)

# Save Contacts in JSON File
with open("contacts.json", "w") as file:
    json.dump(contacts, file, indent=4)

print("\nContact Saved Successfully!")

# Display Contacts
with open("contacts.json", "r") as file:
    data = json.load(file)

print("\nContact Book:")

for contact in data:
    print("Name:", contact["name"])
    print("Phone:", contact["phone"])