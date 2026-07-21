"""Beginner-friendly BMI calculator."""


# This function calculates BMI using the formula:
# BMI = weight / (height x height)
def calculate_bmi(weight, height):
    """Calculate BMI using the formula BMI = weight / height^2."""
    bmi = weight / (height * height)  # Divide weight by height squared
    return bmi


# This function gives a simple health category based on the BMI value
def get_bmi_category(bmi):
    """Return a simple health category based on BMI."""
    if bmi < 18.5:
        return "Underweight"  # BMI is lower than normal
    elif bmi < 25:
        return "Normal weight"  # BMI is in a healthy range
    elif bmi < 30:
        return "Overweight"  # BMI is higher than normal
    else:
        return "Obese"  # BMI is much higher than normal


# This is the main part of the program
def main():
    """Run the BMI calculator in a loop until the user chooses to exit."""
    print("Welcome to the BMI Calculator!")
    print("This program helps you check your BMI.")

    # Keep asking the user until they choose to stop
    while True:
        try:
            # Ask the user for weight in kilograms
            weight = float(input("Enter your weight in kilograms: ").strip())

            # Ask the user for height in meters
            height = float(input("Enter your height in meters (example: 1.75): ").strip())

            # Check if the values are valid before calculating
            if weight <= 0 or height <= 0:
                print("Please enter values greater than 0.")
                continue  # Start the loop again

            # Give a helpful hint if the user may have entered centimeters by mistake
            if height > 3:
                print("Tip: height should be entered in meters, not centimeters.")
                print("Example: 1.75 means 175 cm.")

            # Calculate the BMI and show the result
            bmi = calculate_bmi(weight, height)
            print(f"Your BMI is: {bmi:.2f}")
            print(f"Category: {get_bmi_category(bmi)}")

        except ValueError:
            # This happens when the user types letters instead of numbers
            print("Please enter valid numbers only.")

        except Exception as error:
            # Catch any other unexpected problem
            print(f"An unexpected error happened: {error}")

        # Ask if the user wants to calculate again
        again = input("Do you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the BMI Calculator. Goodbye!")
            break  # Exit the loop


if __name__ == "__main__":
    main()
