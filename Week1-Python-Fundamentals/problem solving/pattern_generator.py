"""Star and Number Pattern Generator

Beginner-friendly script that prints simple star and number patterns like
pyramids. It uses loops, validates user input with try/except, includes
comments explaining the logic, and allows repeated use with a friendly exit.
"""


def star_pyramid(rows):
    """Print a simple star pyramid with the given number of rows."""
    for i in range(1, rows + 1):
        spaces = rows - i
        stars = 2 * i - 1
        print(" " * spaces + "*" * stars)


def number_pyramid(rows):
    """Print a simple number pyramid with the given number of rows."""
    for i in range(1, rows + 1):
        spaces = rows - i
        line_numbers = " ".join(str(j) for j in range(1, i + 1))
        print(" " * spaces + line_numbers)


def print_menu():
    """Show the pattern selection menu."""
    print("\nPattern Generator Menu")
    print("1. Star pyramid")
    print("2. Number pyramid")
    print("3. Exit")


def main():
    print("Welcome to the Pattern Generator!")
    print("Choose a pattern and enter how many rows you want.")
    print("Type 'q', 'quit', or 'exit' at any menu prompt to leave.\n")

    while True:
        print_menu()
        choice = input("Enter your choice (1-3): ").strip()
        if choice.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Pattern Generator!")
            break

        try:
            option = int(choice)
        except ValueError:
            print("Please choose 1, 2, or 3.\n")
            continue

        if option == 3:
            print("Goodbye — thanks for using the Pattern Generator!")
            break

        if option not in (1, 2):
            print("Please choose 1, 2, or 3.\n")
            continue

        rows_input = input("Enter the number of rows: ").strip()
        try:
            rows = int(rows_input)
            if rows <= 0:
                print("Please enter a positive integer for rows.\n")
                continue
        except ValueError:
            print("Please enter a valid whole number for rows.\n")
            continue

        print()
        if option == 1:
            star_pyramid(rows)
        else:
            number_pyramid(rows)
        print()

        again = input("Print another pattern? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
