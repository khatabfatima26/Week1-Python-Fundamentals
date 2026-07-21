"""Password Strength Checker

Beginner-friendly script that checks password strength using loops.
It validates the password for length, uppercase letters, digits, and special characters.
The program includes input validation, clear prompts, comments, and a repeat loop.
"""


def check_password_strength(password):
    """Return a dictionary with password strength checks."""
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    strength = {
        "length": False,
        "uppercase": False,
        "digit": False,
        "special": False,
    }

    # Loop through each character in the password to update checks
    for char in password:
        if char.isupper():
            strength["uppercase"] = True
        if char.isdigit():
            strength["digit"] = True
        if char in special_characters:
            strength["special"] = True

    if len(password) >= 8:
        strength["length"] = True

    return strength


def main():
    print("Welcome to the Password Strength Checker!")
    print("I will check if your password has:")
    print("- at least 8 characters")
    print("- one uppercase letter")
    print("- one number")
    print("- one special character")
    print("Type 'q', 'quit', or 'exit' to leave the program at any time.\n")

    while True:
        password = input("Enter a password to check (or 'q' to quit): ").strip()

        if password.lower() in ("q", "quit", "exit"):
            print("Goodbye — thanks for using the Password Strength Checker!")
            break

        try:
            if not password:
                raise ValueError("Empty password")
        except ValueError:
            print("Please enter a password.\n")
            continue

        results = check_password_strength(password)
        print("Password strength results:")
        print(f"Length at least 8: {'Yes' if results['length'] else 'No'}")
        print(f"Contains uppercase: {'Yes' if results['uppercase'] else 'No'}")
        print(f"Contains number: {'Yes' if results['digit'] else 'No'}")
        print(f"Contains special character: {'Yes' if results['special'] else 'No'}")

        if all(results.values()):
            print("Your password is strong!\n")
        else:
            print("Your password could be stronger. Try adding the missing items above.\n")

        again = input("Check another password? (y/n): ").strip().lower()
        if again != 'y':
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == "__main__":
    main()
