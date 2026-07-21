"""Fibonacci Series Generator (iterative)

Beginner-level script that generates the first `n` numbers of the Fibonacci
series using a loop (no recursion). It includes input validation with
try/except, helpful comments, clear prompts, and a loop so the user can
generate multiple series in one run.
"""

def fibonacci(n):
	"""Return a list with the first `n` Fibonacci numbers.

	Uses an iterative approach which is easy to follow for beginners.
	"""
	if n == 1:
		return [0]
	seq = [0, 1]
	# Build the sequence up to n terms
	while len(seq) < n:
		seq.append(seq[-1] + seq[-2])
	return seq


def main():
	"""Interactive loop: prompt user, validate input, generate sequence."""
	print("Welcome to the Fibonacci Series Generator!")
	print("Enter how many terms you want (a positive whole number).")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		user_input = input("Enter number of terms (or 'q' to quit): ").strip()

		# Friendly exit options
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the Fibonacci generator!")
			break

		# Validate input is an integer
		try:
			n = int(user_input)
		except ValueError:
			print("Please enter a valid whole number (e.g., 1, 5, 10).\n")
			continue

		# Validate positive
		if n <= 0:
			print("Please enter a positive integer greater than zero.\n")
			continue

		# Generate and display the sequence
		seq = fibonacci(n)
		print(f"First {n} Fibonacci term{'s' if n != 1 else ''}: {seq}\n")

		# Ask if the user wants another
		again = input("Generate another sequence? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

