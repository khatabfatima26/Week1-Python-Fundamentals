"""Word Frequency Counter

Beginner-friendly script that counts how often each word appears in a paragraph.
It uses loops, validates user input with try/except, explains each step with
comments, presents clear prompts, and allows repeated use with a friendly exit.
"""


def count_word_frequency(text):
    """Return a dictionary of word frequencies from the input text."""
    text = text.lower()
    for ch in ".,!?;:\n":
        text = text.replace(ch, " ")

    words = text.split()
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


def main():
    print("Welcome to the Word Frequency Counter!")
    print("Enter a paragraph, and I will count each word.")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        paragraph = input("Enter a paragraph (or 'q' to quit): ").strip()

        if paragraph.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Word Frequency Counter!")
            break

        try:
            if not paragraph:
                raise ValueError("Empty paragraph")
        except ValueError:
            print("Please enter at least one word.\n")
            continue

        frequencies = count_word_frequency(paragraph)
        print("Word frequencies:")
        for word, count in frequencies.items():
            print(f"{word}: {count}")
        print()

        again = input("Count words in another paragraph? (y/n): ").strip().lower()
        if again != "y":
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
