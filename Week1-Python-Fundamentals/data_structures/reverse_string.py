"""Reverse a String

Beginner-friendly script that reverses a string entered by the user.
It uses a loop instead of recursion, validates the input with try/except,
provides clear prompts, explains the logic with comments, and allows
repeated uses with a friendly exit option.
"""


def reverse_string(text):
    """Return the reverse of the given text using a loop."""
    reversed_text = ""
    index = len(text) - 1
    while index >= 0:
        reversed_text += text[index]
        index -= 1
    return reversed_text


def main():
    print("Welcome to the String Reverser!")
    print("Enter a sentence or word and I will reverse it for you.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter text to reverse (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the String Reverser!")
            break

        try:
            if not user_input:
                raise ValueError("Empty input")
        except ValueError:
            print("Please enter some text to reverse.\n")
            continue

        result = reverse_string(user_input)
        print(f"Reversed text: {result}\n")

        again = input("Reverse another text? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
