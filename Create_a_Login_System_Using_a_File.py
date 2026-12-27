
while True:

    print("\n====== LOGIN SYSTEM ======")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        with open("users.txt", "w") as file:
            file.write(username + "\n")
            file.write(password + "\n")

        print("Registration Successful!")

    elif choice == "2":

        try:
            username = input("Enter Username: ")
            password = input("Enter Password: ")

            with open("users.txt", "r") as file:
                saved_username = file.readline().strip()
                saved_password = file.readline().strip()

            if username == saved_username and password == saved_password:
                print("Login Successful! Welcome", username)
            else:
                print("Invalid Username or Password!")

        except FileNotFoundError:
            print("Please Register First!")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
