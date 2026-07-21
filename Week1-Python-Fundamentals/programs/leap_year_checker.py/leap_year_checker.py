"""Leap Year Checker

Beginner-friendly script that checks whether a given year is a leap year.
Uses a loop (allows multiple checks), input validation with try/except,
clear prompts, and comments explaining the logic so it's easy to follow.
"""

def is_leap_year(year):
	"""Return True if `year` is a leap year, False otherwise.

	Rules used:
	- Every year divisible by 4 is a leap year,
	  except years divisible by 100 are not leap years,
	  unless the year is also divisible by 400.
	"""
	return (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0)


def main():
	"""Interactive loop that prompts the user and displays results."""
	print("Welcome to the Leap Year Checker!")
	print("Enter a year and I'll tell you whether it's a leap year.")
	print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

	while True:
		user_input = input("Enter a year (or 'q' to quit): ").strip()

		# Allow the user to exit cleanly
		if user_input.lower() in ("q", "quit", "exit"):
			print("Goodbye — thanks for using the Leap Year Checker!")
			break

		# Validate input is an integer
		try:
			year = int(user_input)
		except ValueError:
			print("That doesn't look like a whole number. Please enter a valid year.\n")
			continue

		# Optionally, check for a reasonable range (non-negative)
		if year < 0:
			print("Please enter a non-negative year (e.g., 0, 1996, 2024).\n")
			continue

		# Determine and display whether it's a leap year
		if is_leap_year(year):
			print(f"{year} is a leap year.\n")
		else:
			print(f"{year} is not a leap year.\n")

		# Ask if the user wants to check another year
		again = input("Check another year? (y/n): ").strip().lower()
		if again != "y":
			print("Okay — have a great day! Goodbye.")
			break


if __name__ == "__main__":
	main()

