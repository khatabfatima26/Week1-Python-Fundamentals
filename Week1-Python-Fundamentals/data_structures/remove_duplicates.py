"""Remove Duplicates from a List

Beginner-friendly script that removes duplicate values from a list of numbers.
It uses loops and explicit checks rather than built-in removal helpers, validates
input with try/except, explains each step with comments, and allows repeated use.
"""


def parse_number_list(text):
    """Parse a comma-separated string into a list of floats."""
    parts = text.split(",")
    numbers = []

    for part in parts:
        part = part.strip()
        if part:
            numbers.append(float(part))

    return numbers


def remove_duplicates(numbers):
    """Return a new list with duplicates removed using a loop."""
    unique_numbers = []

    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)

    return unique_numbers


def main():
    print("Welcome to the Remove Duplicates program!")
    print("Enter a list of numbers and I will remove repeated values.")
    print("Example input: 2, 5, 2, 3, 5")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter numbers separated by commas (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using Remove Duplicates!")
            break

        try:
            numbers = parse_number_list(user_input)
            if not numbers:
                raise ValueError("No numbers entered")
        except ValueError:
            print("Please enter at least one number, separated by commas.\n")
            continue

        result = remove_duplicates(numbers)
        print(f"Original list: {numbers}")
        print(f"List without duplicates: {result}\n")

        again = input("Remove duplicates from another list? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
