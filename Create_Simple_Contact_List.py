contacts = {}

while True:

    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        name = input("Enter Contact Name: ")
        phone = input("Enter Phone Number: ")

        contacts[name] = phone

        print("Contact Added Successfully!")

    elif choice == 2:

        print("\n===== YOUR CONTACT LIST =====")

        if len(contacts) == 0:
            print("Contact List is Empty!")

        else:
            for name, phone in contacts.items():
                print(name, ":", phone)

    elif choice == 3:

        name = input("Enter Name to Search: ")

        if name in contacts:
            print("Contact Found!")
            print("Name :", name)
            print("Phone:", contacts[name])

        else:
            print("Contact Not Found!")

    elif choice == 4:

        name = input("Enter Name to Delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact Deleted Successfully!")

        else:
            print("Contact Not Found!")

    elif choice == 5:

        print("Thank You for Using Contact Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")