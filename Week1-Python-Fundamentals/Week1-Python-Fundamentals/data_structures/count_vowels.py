"""Count Vowels in a String

Beginner-friendly script that counts the vowels (a, e, i, o, u) in a sentence.
It uses a loop to check each character, input validation with try/except, clear prompts,
comments explaining the logic, and allows repeated use with a friendly exit option.
"""


def count_vowels(text):
    """Return the number of vowels in the text."""
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


def main():
    print("Welcome to the Vowel Counter!")
    print("Enter a sentence and I will count all the vowels in it.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        user_input = input("Enter a sentence (or 'q' to quit): ").strip()

        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Vowel Counter!")
            break

        try:
            if not user_input:
                raise ValueError("Empty input")
        except ValueError:
            print("Please enter a sentence with at least one character.\n")
            continue

        vowel_count = count_vowels(user_input)
        print(f"The sentence contains {vowel_count} vowel{'s' if vowel_count != 1 else ''}.\n")

        again = input("Count vowels in another sentence? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
