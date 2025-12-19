# Number Guessing Game

# Fixed number to guess
secret_number = 10

# Variable to count attempts
attempts = 0

# Loop until the correct number is guessed
while True:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess == secret_number:
        print("Correct! You guessed the number.")
        print("Total attempts:", attempts)
        break
    else:
        print("Wrong guess, try again.")
