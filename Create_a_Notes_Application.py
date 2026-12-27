
while True:

    print("\n====== MY NOTES APPLICATION ======")
    print("1. Create Note")
    print("2. View Notes")
    print("3. Add New Note")
    print("4. Search Note")
    print("5. Delete All Notes")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        title = input("Enter Note Title: ")
        description = input("Enter Note Description: ")

        try:
            with open("my_file.txt", "w") as file:
                file.write("Title: " + title + "\n")
                file.write("Description: " + description + "\n")

            print("Note Created Successfully!")

        except Exception as e:
            print("Error:", e)

    elif choice == "2":

        try:
            with open("my_file.txt", "r") as file:
                content = file.read()

                if content:
                    print("\n====== YOUR NOTE ======")
                    print(content)
                else:
                    print("No Notes Available!")

        except FileNotFoundError:
            print("Notes File Not Found!")

    elif choice == "3":

        new_note = input("Enter New Note: ")

        try:
            with open("my_file.txt", "a") as file:
                file.write("\n" + new_note)

            print("New Note Added Successfully!")

        except Exception as e:
            print("Error:", e)

    elif choice == "4":

        search_word = input("Enter Word to Search: ")

        try:
            with open("my_file.txt", "r") as file:
                content = file.read()

                if search_word.lower() in content.lower():
                    print("Word Found in Notes!")
                else:
                    print("Word Not Found!")

        except FileNotFoundError:
            print("Notes File Not Found!")

    elif choice == "5":

        try:
            with open("my_file.txt", "w") as file:
                file.write("")

            print("All Notes Deleted Successfully!")

        except Exception as e:
            print("Error:", e)

    elif choice == "6":
        print("Thank You for Using Notes Application!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
