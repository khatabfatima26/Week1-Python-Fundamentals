"""Simple Even/Odd Number Checker

Beginner-level script that asks the user for an integer, tells whether
the number is even or odd, and allows the user to check multiple numbers.
Includes input validation using try/except and clear, friendly prompts.
"""

def is_even(n):
	"""Return True if `n` is even, False otherwise.

	This helper keeps the main logic simple and easy to read.
	"""
	return n % 2 == 0


def main():
	"""Main loop: repeated prompts, validation, and user-friendly messages."""
	print("Welcome to the Even/Odd Checker!")
	print("Enter a whole number and I'll tell you whether it's even or odd.")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		# Prompt the user for input
		user_input = input("Enter an integer (or 'q' to quit): ").strip()

		# Allow the user to exit using common words
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the checker!")
			break

		# Validate that the input is an integer
		try:
			number = int(user_input)
		except ValueError:
			# If conversion fails, explain and restart the loop
			print("That's not a valid whole number. Please try again (e.g., 4, -3, 0).\n")
			continue

		# Use the helper function to determine parity
		if is_even(number):
			print(f"{number} is even.\n")
		else:
			print(f"{number} is odd.\n")

		# Ask the user whether they want to check another number
		again = input("Check another number? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

