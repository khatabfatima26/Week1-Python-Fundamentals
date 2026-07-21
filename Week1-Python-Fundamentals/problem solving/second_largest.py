"""Find the Second Largest Number in a List

Beginner-friendly script that finds the second largest number in a list
using loops instead of built-in functions like sort() or max(). Includes
input validation with try/except, clear prompts, comments, and a repeat loop.
"""


def parse_number_list(text):
    """Convert comma-separated text into a list of floats."""
    parts = text.split(",")
    numbers = []

    for part in parts:
        part = part.strip()
        if part:
            numbers.append(float(part))

    return numbers


def find_second_largest(numbers):
    """Return the second largest number in the list using loops."""
    largest = None
    second = None

    for number in numbers:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second


def main():
    print("Welcome to the Second Largest Number Finder!")
    print("Enter a list of numbers separated by commas.")
    print("I will find the second largest value in the list.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter numbers separated by commas (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Second Largest Number Finder!")
            break

        try:
            numbers = parse_number_list(user_input)
            if len(numbers) < 2:
                raise ValueError("Need at least two numbers")
        except ValueError:
            print("Please enter at least two valid numbers separated by commas.\n")
            continue

        second_largest = find_second_largest(numbers)
        if second_largest is None:
            print("All numbers are the same; there is no second largest value.\n")
        else:
            print(f"The second largest number is: {second_largest}\n")

        again = input("Find another second largest number? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
