password = "python123"
attempts = 0
max_attempts = 3

print("Welcome to Password Guessing Game!")

while attempts < max_attempts:
    guess = input("Enter Your Password: ")
    attempts += 1

    if guess == password:
        print("Access Granted! Welcome.")
        break
    else:
        remaining = max_attempts - attempts
        print("Incorrect Password!")

        if remaining > 0:
            print("Attempts Remaining:", remaining)

else:
    print("Access Denied!")
    print("You Have Used All Your Attempts.")