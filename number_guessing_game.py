
# ==========================================
# PROJECT 02: NUMBER GUESSING GAME
# Author: Shreja Verma
# Description: Guess the randomly generated number
# ==========================================

import random

# Display welcome message
print("====================================")
print("       NUMBER GUESSING GAME")
print("====================================")

print("\nI have selected a number between 1 and 100.")
print("Try to guess the correct number!")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Count the number of attempts
attempts = 0

# Start the game
while True:

    # Take the player's guess
    try:
        guess = int(input("\nEnter your guess: "))

    except ValueError:
        print("Please enter a valid whole number!")
        continue

    # Check whether the guess is within the range
    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        continue

    # Increase attempt count
    attempts += 1

    # Compare the guess with the secret number
    if guess < secret_number:
        print("Too low! Try a higher number.")

    elif guess > secret_number:
        print("Too high! Try a lower number.")

    else:
        print("\nCongratulations! You guessed it correctly!")
        print("The secret number was:", secret_number)
        print("Total attempts:", attempts)
        break

# End message
print("\nThank you for playing!")
