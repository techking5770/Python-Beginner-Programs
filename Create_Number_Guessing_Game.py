import random
secret_number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")
print("Guess a Number Between 1 and 100")

while True:
    guess = int(input("Enter Your Guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too Low! Try Again.")

    elif guess > secret_number:
        print("Too High! Try Again.")

    else:
        print("Congratulations! You Guessed the Correct Number.")
        print("Total Attempts:", attempts)
        break