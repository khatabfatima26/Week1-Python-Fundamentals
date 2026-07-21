"""Multiplication Table Printer

Beginner-level script that prints the multiplication table for a number.
It uses loops (no recursion), validates user input with try/except,
includes comments explaining each part, and allows repeated use.
"""

def print_table(number, upto=10):
	"""Print multiplication table for `number` from 1 to `upto`."""
	for i in range(1, upto + 1):
		print(f"{number} x {i} = {number * i}")


def main():
	"""Interactive loop: prompt user, validate, print table, repeat."""
	print("Welcome to the Multiplication Table Printer!")
	print("I'll print a simple multiplication table for any whole number.")
	print("Press Enter to use the default number of rows (10).")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		# Ask for the base number
		user_input = input("Enter a whole number (or 'q' to quit): ").strip()

		# Friendly exit
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the Multiplication Table Printer!")
			break

		# Validate the base number is an integer
		try:
			number = int(user_input)
		except ValueError:
			print("Please enter a valid whole number (e.g., 5, -3, 0).\n")
			continue

		# Ask how many rows the user wants (optional)
		rows_input = input("How many rows? (press Enter for 10): ").strip()
		if rows_input == "":
			rows = 10
		else:
			try:
				rows = int(rows_input)
				if rows <= 0:
					print("Please enter a positive integer for rows. Using default 10.\n")
					rows = 10
			except ValueError:
				print("Invalid number of rows. Using default 10.\n")
				rows = 10

		# Print the table
		print(f"\nMultiplication table for {number} (1 to {rows}):")
		print_table(number, rows)
		print()

		# Ask whether to run again
		again = input("Print another table? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

