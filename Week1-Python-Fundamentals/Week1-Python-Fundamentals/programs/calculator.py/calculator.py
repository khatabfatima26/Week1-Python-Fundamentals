"""Beginner-friendly simple calculator."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the division of two numbers."""
    if b == 0:
        raise ZeroDivisionError("You cannot divide by zero.")
    return a / b


def main():
    """Run the calculator in a loop until the user chooses to exit."""
    print("Welcome to the Simple Calculator!")
    print("You can do addition, subtraction, multiplication, and division.")

    while True:
        try:
            # Ask the user for the first number
            num1 = float(input("Enter the first number: ").strip())

            # Ask the user for the second number
            num2 = float(input("Enter the second number: ").strip())

            # Ask the user to choose an operation
            operation = input("Choose an operation (+, -, *, /): ").strip()

            # Check which operation the user chose and calculate the result
            if operation == "+":
                result = add(num1, num2)
            elif operation == "-":
                result = subtract(num1, num2)
            elif operation == "*":
                result = multiply(num1, num2)
            elif operation == "/":
                result = divide(num1, num2)
            else:
                print("Please choose a valid operator.")
                continue

            print(f"Result: {result}")

        except ValueError:
            # This happens when the user types letters instead of numbers
            print("Please enter valid numbers only.")

        except ZeroDivisionError as error:
            # This happens when the user tries to divide by zero
            print(error)

        except Exception as error:
            # Catch any other unexpected error
            print(f"An unexpected error happened: {error}")

        # Ask if the user wants to use the calculator again
        again = input("Do you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the Simple Calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
