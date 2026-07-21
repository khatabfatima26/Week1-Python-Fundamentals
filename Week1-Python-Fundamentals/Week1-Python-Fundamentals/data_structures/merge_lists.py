"""Merge Two Lists and Sort

Beginner-friendly script that asks the user for two lists of numbers,
merges them, sorts the result with loops instead of built-in sort,
and shows the sorted list. Includes input validation, comments, clear
prompts, and a repeat loop with friendly exit.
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


def merge_lists(list1, list2):
    """Merge two lists into one list using a loop."""
    merged = []
    for item in list1:
        merged.append(item)
    for item in list2:
        merged.append(item)
    return merged


def sort_list(numbers):
    """Sort a list of numbers using a simple loop-based algorithm."""
    sorted_list = numbers[:]
    n = len(sorted_list)

    for i in range(n):
        for j in range(i + 1, n):
            if sorted_list[j] < sorted_list[i]:
                sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]

    return sorted_list


def main():
    print("Welcome to the Merge and Sort Lists program!")
    print("You can enter two lists of numbers, and I will merge and sort them.")
    print("Example input: 5, 2, 10")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        input1 = input("Enter the first list of numbers separated by commas (or 'q' to quit): ").strip()
        if input1.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using Merge and Sort Lists!")
            break

        input2 = input("Enter the second list of numbers separated by commas: ").strip()
        if input2.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using Merge and Sort Lists!")
            break

        try:
            list1 = parse_number_list(input1)
            list2 = parse_number_list(input2)
            if not list1 and not list2:
                raise ValueError("No numbers provided")
        except ValueError:
            print("Please enter at least one valid number in each list.\n")
            continue

        merged = merge_lists(list1, list2)
        sorted_result = sort_list(merged)

        print(f"Merged list: {merged}")
        print(f"Sorted list: {sorted_result}\n")

        again = input("Merge and sort another pair of lists? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
