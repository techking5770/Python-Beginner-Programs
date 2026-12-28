import json

inventory = []

# Take Product Details
name = input("Enter Product Name: ")
price = float(input("Enter Product Price: "))
quantity = int(input("Enter Product Quantity: "))

# Store Product Details
product = {
    "name": name,
    "price": price,
    "quantity": quantity
}

inventory.append(product)

# Write Data into JSON File
with open("inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)

print("\nProduct Added Successfully!")

# Read Data from JSON File
with open("inventory.json", "r") as file:
    data = json.load(file)

# Display Inventory
print("\nInventory Details:")

for product in data:
    print("Product:", product["name"])
    print("Price:", product["price"])
    print("Quantity:", product["quantity"])