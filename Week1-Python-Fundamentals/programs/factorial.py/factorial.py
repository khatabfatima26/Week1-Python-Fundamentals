"""Factorial Calculator (loop-based)

Beginner-level script that calculates the factorial of a non-negative
integer using a loop (no recursion). Includes input validation with
try/except, clear prompts, comments explaining the logic, and a loop
so the user can calculate multiple factorials in one run.
"""

def factorial(n):
	"""Return the factorial of `n` computed with an iterative loop.

	Example: factorial(5) == 5 * 4 * 3 * 2 * 1 == 120
	"""
	result = 1
	# Multiply result by each integer from 2 up to n
	for i in range(2, n + 1):
		result *= i
	return result


def main():
	"""Main interactive loop: prompt, validate, compute, and repeat."""
	print("Welcome to the Factorial Calculator!")
	print("Enter a non-negative whole number and I'll compute its factorial.")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		# Get input from the user
		user_input = input("Enter a non-negative integer (or 'q' to quit): ").strip()

		# Allow friendly exit commands
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the Factorial Calculator!")
			break

		# Validate input: it must be an integer
		try:
			n = int(user_input)
		except ValueError:
			# If conversion fails, tell the user and continue the loop
			print("That's not a valid whole number. Please enter 0 or a positive integer.\n")
			continue

		# Validate that the integer is non-negative
		if n < 0:
			print("Please enter a non-negative integer (0 or greater).\n")
			continue

		# Calculate factorial using the loop-based helper
		fact = factorial(n)
		print(f"The factorial of {n} is {fact}.\n")

		# Ask whether to compute another factorial
		again = input("Calculate another factorial? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

