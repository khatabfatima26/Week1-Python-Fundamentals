"""Palindrome Checker

Beginner-friendly script that checks whether a string is a palindrome.
It uses loops instead of recursion, validates user input with try/except,
provides clear prompts, and allows repeated checks with a friendly exit.
"""


def is_palindrome(text):
    """Return True if text is a palindrome, False otherwise."""
    normalized = text.lower().replace(" ", "")
    left = 0
    right = len(normalized) - 1

    while left < right:
        if normalized[left] != normalized[right]:
            return False
        left += 1
        right -= 1

    return True


def main():
    print("Welcome to the Palindrome Checker!")
    print("Enter a word or phrase and I'll tell you whether it is a palindrome.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter text to check (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Palindrome Checker!")
            break

        try:
            if not user_input:
                raise ValueError("Empty input")
        except ValueError:
            print("Please enter some text to check.\n")
            continue

        if is_palindrome(user_input):
            print(f"'{user_input}' is a palindrome.\n")
        else:
            print(f"'{user_input}' is not a palindrome.\n")

        again = input("Check another text? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
