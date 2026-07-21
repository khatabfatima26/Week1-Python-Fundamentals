"""Prime Number Checker (loop-based)

Beginner-level script that checks whether a given integer is prime.
Uses a simple loop-based primality test, includes input validation
with try/except, clear prompts, explanatory comments, and a loop to
allow multiple checks with a friendly exit option.
"""

def is_prime(n):
	"""Return True if n is prime, False otherwise.

	This uses a loop up to the square root of n to check for divisors.
	It's efficient enough for beginner exercises and avoids recursion.
	"""
	if n <= 1:
		return False
	if n <= 3:
		return True
	if n % 2 == 0:
		return False

	i = 3
	# Check only odd divisors up to sqrt(n)
	while i * i <= n:
		if n % i == 0:
			return False
		i += 2
	return True


def main():
	"""Main interactive loop: prompt, validate, check primality, repeat."""
	print("Welcome to the Prime Number Checker!")
	print("Enter a whole number and I'll tell you whether it's prime.")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		user_input = input("Enter an integer (or 'q' to quit): ").strip()

		# Friendly exit
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the Prime Number Checker!")
			break

		# Validate input is an integer
		try:
			num = int(user_input)
		except ValueError:
			print("Please enter a valid whole number (e.g., 2, 17, 100).\n")
			continue

		# Use helper to determine primality and show result
		if is_prime(num):
			print(f"{num} is a prime number.\n")
		else:
			print(f"{num} is not a prime number.\n")

		# Ask whether the user wants to check another number
		again = input("Check another number? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

