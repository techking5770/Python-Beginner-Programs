cart = []

while True:
    print("\n===== SHOPPING CART =====")
    print("1. Add Product")
    print("2. View Cart")
    print("3. Calculate Total")
    print("4. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        product = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))

        cart.append([product, price])

        print("Product Added Successfully!")

    elif choice == 2:
        print("\n===== YOUR CART =====")

        if len(cart) == 0:
            print("Your Cart is Empty!")

        else:
            for item in cart:
                print(item[0], "-", item[1])

    elif choice == 3:
        total = 0

        for item in cart:
            total += item[1]

        print("Total Amount:", total)

    elif choice == 4:
        print("Thank You for Shopping!")
        break

    else:
        print("Invalid Choice! Please Try Again.")