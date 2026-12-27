
while True:

    print("\n====== CONTACT BOOK ======")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        name = input("Enter Contact Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email Address: ")

        with open("contacts.txt", "a") as file:
            file.write(name + "," + phone + "," + email + "\n")

        print("Contact Added Successfully!")

    elif choice == "2":

        try:
            with open("contacts.txt", "r") as file:
                content = file.readlines()

                if content:
                    print("\n====== SAVED CONTACTS ======")

                    for contact in content:
                        name, phone, email = contact.strip().split(",")

                        print("Name:", name)
                        print("Phone:", phone)
                        print("Email:", email)
                        print("----------------------")

                else:
                    print("No Contacts Found!")

        except FileNotFoundError:
            print("Contact File Not Found!")

    elif choice == "3":

        search_name = input("Enter Name to Search: ")

        try:
            with open("contacts.txt", "r") as file:
                found = False

                for contact in file:
                    name, phone, email = contact.strip().split(",")

                    if search_name.lower() == name.lower():
                        print("\nContact Found!")
                        print("Name:", name)
                        print("Phone:", phone)
                        print("Email:", email)

                        found = True
                        break

                if found == False:
                    print("Contact Not Found!")

        except FileNotFoundError:
            print("Contact File Not Found!")

    elif choice == "4":

        delete_name = input("Enter Name to Delete: ")

        try:
            with open("contacts.txt", "r") as file:
                contacts = file.readlines()

            with open("contacts.txt", "w") as file:

                found = False

                for contact in contacts:
                    name, phone, email = contact.strip().split(",")

                    if name.lower() == delete_name.lower():
                        found = True
                    else:
                        file.write(contact)

            if found:
                print("Contact Deleted Successfully!")
            else:
                print("Contact Not Found!")

        except FileNotFoundError:
            print("Contact File Not Found!")

    elif choice == "5":
        print("Thank You for Using Contact Book!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
