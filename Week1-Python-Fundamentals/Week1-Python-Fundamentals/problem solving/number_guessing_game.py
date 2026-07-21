"""Random Number Guessing Game with Hints

Beginner-level game that asks the user to guess a randomly chosen number.
Hints tell the player whether the guess is too high or too low. The game
uses loops, input validation, clear prompts, and a friendly repeat/exit flow.
"""

import random


def main():
    print("Welcome to the Number Guessing Game!")
    print("I will choose a number between 1 and 100.")
    print("Try to guess it. I will give you hints if your guess is too high or too low.")
    print("Type 'q' to quit at any time.\n")

    while True:
        target = random.randint(1, 100)
        attempts = 0

        while True:
            user_input = input("Enter your guess (1-100) or 'q' to quit: ").strip()
            if user_input.lower() == 'q':
                print("Goodbye — thanks for playing the Number Guessing Game!")
                return

            try:
                guess = int(user_input)
            except ValueError:
                print("Please enter a whole number between 1 and 100.")
                continue

            if guess < 1 or guess > 100:
                print("Your guess must be between 1 and 100.")
                continue

            attempts += 1
            if guess < target:
                print("Too low. Try a higher number.")
            elif guess > target:
                print("Too high. Try a lower number.")
            else:
                print(f"Correct! The number was {target}.")
                print(f"You guessed it in {attempts} attempt{'s' if attempts != 1 else ''}.\n")
                break

        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
