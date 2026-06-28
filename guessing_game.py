"""
Program: Random Number Guessing Game
Author: Safiyo Mohamed
Purpose: A simple number guessing game using Python fundamentals.
Resources: Python Crash Course Chapters 1-7
Date: 6/28/2026
"""
import random
# Game initialized with random module for number generation

play_again = "yes"

# Main game loop handles guessing until correct answer is found

while play_again == "yes":

    print("\nWelcome to the Number Guessing Game!")

    name = input("What is your name? ").strip()
    print("Hello, " + name + "!")
    
    # Difficulty selection controls number range for gameplay balance
    
    print("\nChoose a difficulty level:")
    print("Easy (1-10)")
    print("Medium (1-50)")
    print("Hard (1-100)")

    difficulty = input("Type easy, medium, or hard: ").lower()

    if difficulty == "easy":
        low = 1
        high = 10

    elif difficulty == "medium":
        low = 1
        high = 50

    elif difficulty == "hard":
        low = 1
        high = 100

    else:
        print("Invalid choice. Defaulting to Easy.")
        low = 1
        high = 10

    secret_number = random.randint(low, high)

    guess_count = 0
    previous_guesses = []

    print(f"\nI'm thinking of a number between {low} and {high}!")

    while True:
        guess = int(input("Take a guess: "))

        guess_count += 1
        previous_guesses.append(guess)

        if guess < secret_number:
            print("Too low!")

        elif guess > secret_number:
            print("Too high!")

        else:
            print("Correct!")
            print("You got it in " + str(guess_count) + " guesses!")
            break

    print("\nYour guesses were:")
    for g in previous_guesses:
        print(g)

    play_again = input("\nPlay again? (yes/no): ").lower()

print("\nThanks for playing! Good job, " + name + "!")