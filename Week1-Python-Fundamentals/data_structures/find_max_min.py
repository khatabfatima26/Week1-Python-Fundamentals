"""Find maximum and minimum values in a list without built-in max()/min().

Beginner-friendly script that asks the user to enter a list of numbers,
then finds the largest and smallest values using loops only. It includes
input validation with try/except, comments for each part, clear prompts,
and a repeating loop with a friendly exit option.
"""


def find_max_min(numbers):
    """Return a tuple (max_value, min_value) from the list using loops."""
    max_value = numbers[0]
    min_value = numbers[0]

    for number in numbers:
        if number > max_value:
            max_value = number
        if number < min_value:
            min_value = number

    return max_value, min_value


def parse_number_list(text):
    """Parse a comma-separated string into a list of floats."""
    parts = text.split(",")
    numbers = []

    for part in parts:
        part = part.strip()
        if part:
            numbers.append(float(part))

    return numbers


def main():
    print("Welcome to the Max/Min Finder!")
    print("Enter a list of numbers separated by commas.")
    print("Example: 5, 2, 10, -3")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter numbers separated by commas (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Max/Min Finder!")
            break

        try:
            numbers = parse_number_list(user_input)
            if not numbers:
                raise ValueError("No numbers provided")
        except ValueError:
            print("Please enter at least one valid number, separated by commas.\n")
            continue

        max_value, min_value = find_max_min(numbers)
        print(f"Maximum value: {max_value}")
        print(f"Minimum value: {min_value}\n")

        again = input("Find max/min for another list? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
