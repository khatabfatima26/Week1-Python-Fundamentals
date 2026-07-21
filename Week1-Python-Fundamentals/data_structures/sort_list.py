"""Sort List Ascending and Descending

Beginner-friendly script that sorts a list of numbers either ascending or descending.
It uses loops instead of built-in sorting functions, validates input with try/except,
provides clear prompts, explains the logic with comments, and allows repeated use.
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


def sort_numbers(numbers, direction="ascending"):
    """Sort numbers using a simple loop-based algorithm."""
    sorted_list = numbers[:]
    n = len(sorted_list)

    for i in range(n):
        for j in range(i + 1, n):
            if direction == "ascending":
                if sorted_list[j] < sorted_list[i]:
                    sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]
            else:
                if sorted_list[j] > sorted_list[i]:
                    sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]

    return sorted_list


def main():
    print("Welcome to the Sort List program!")
    print("Enter a list of numbers, and I will sort them ascending or descending.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter numbers separated by commas (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using Sort List!")
            break

        try:
            numbers = parse_number_list(user_input)
            if not numbers:
                raise ValueError("No numbers entered")
        except ValueError:
            print("Please enter at least one valid number, separated by commas.\n")
            continue

        direction = input("Sort ascending or descending? (a/d): ").strip().lower()
        if direction not in ("a", "d"):
            print("Please choose 'a' for ascending or 'd' for descending.\n")
            continue

        order = "ascending" if direction == "a" else "descending"
        sorted_list = sort_numbers(numbers, order)

        print(f"Original list: {numbers}")
        print(f"Sorted list ({order}): {sorted_list}\n")

        again = input("Sort another list? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
