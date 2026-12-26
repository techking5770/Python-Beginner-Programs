inventory = {}

while True:

    print("\n===== INVENTORY SYSTEM =====")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Update Quantity")
    print("4. Delete Product")
    print("5. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        product = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))

        inventory[product] = quantity

        print("Product Added Successfully!")

    elif choice == 2:

        print("\n===== INVENTORY LIST =====")

        if len(inventory) == 0:
            print("Inventory is Empty!")

        else:
            for product, quantity in inventory.items():
                print(product, ":", quantity)

    elif choice == 3:

        product = input("Enter Product Name: ")

        if product in inventory:

            quantity = int(input("Enter New Quantity: "))
            inventory[product] = quantity

            print("Quantity Updated Successfully!")

        else:
            print("Product Not Found!")

    elif choice == 4:

        product = input("Enter Product Name: ")

        if product in inventory:

            del inventory[product]

            print("Product Deleted Successfully!")

        else:
            print("Product Not Found!")

    elif choice == 5:

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")