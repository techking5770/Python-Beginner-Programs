phonebook = {}

while True:

    print("\n===== PHONEBOOK =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        name = input("Enter Contact Name: ")
        phone = input("Enter Phone Number: ")

        if name in phonebook:
            print("Contact Already Exists!")

        else:
            phonebook[name] = phone
            print("Contact Added Successfully!")

    elif choice == 2:

        print("\n===== ALL CONTACTS =====")

        if len(phonebook) == 0:
            print("Phonebook is Empty!")

        else:
            for name, phone in phonebook.items():
                print(name, ":", phone)

    elif choice == 3:

        name = input("Enter Name to Search: ")

        if name in phonebook:
            print("Contact Found!")
            print("Name:", name)
            print("Phone:", phonebook[name])

        else:
            print("Contact Not Found!")

    elif choice == 4:

        name = input("Enter Name to Update: ")

        if name in phonebook:
            new_phone = input("Enter New Phone Number: ")

            phonebook[name] = new_phone

            print("Contact Updated Successfully!")

        else:
            print("Contact Not Found!")

    elif choice == 5:

        name = input("Enter Name to Delete: ")

        if name in phonebook:
            del phonebook[name]

            print("Contact Deleted Successfully!")

        else:
            print("Contact Not Found!")

    elif choice == 6:

        print("Thank You for Using Phonebook!")
        break

    else:
        print("Invalid Choice! Please Try Again.")