"""Temperature Converter: Celsius, Fahrenheit, Kelvin

Beginner-level interactive script to convert temperatures between
Celsius, Fahrenheit, and Kelvin. Uses loops (no recursion), input
validation with try/except, clear prompts, and comments explaining
each step so it's easy for a beginner (AS level) to follow.
"""

def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def c_to_k(c):
    return c + 273.15


def k_to_c(k):
    return k - 273.15


def convert(value, src, dst):
    """Convert numeric temperature `value` from `src` to `dst`.

    src and dst must be one of 'c', 'f', 'k' (case-insensitive).
    """
    src = src.lower()
    dst = dst.lower()

    # If same unit, return the original value
    if src == dst:
        return value

    # Convert src -> dst via Celsius as a pivot when helpful
    if src == 'c' and dst == 'f':
        return c_to_f(value)
    if src == 'f' and dst == 'c':
        return f_to_c(value)
    if src == 'c' and dst == 'k':
        return c_to_k(value)
    if src == 'k' and dst == 'c':
        return k_to_c(value)
    if src == 'f' and dst == 'k':
        # F -> C -> K
        return c_to_k(f_to_c(value))
    if src == 'k' and dst == 'f':
        # K -> C -> F
        return c_to_f(k_to_c(value))

    raise ValueError(f"Unsupported conversion: {src} -> {dst}")


def main():
    print("Welcome to the Temperature Converter!")
    print("You can convert between Celsius (C), Fahrenheit (F), and Kelvin (K).")
    print("Type 'q', 'quit' or 'exit' to leave the program at any time.\n")

    while True:
        # Read source unit
        src = input("Enter source unit (C/F/K) or 'q' to quit: ").strip().lower()
        if src in ('q', 'quit', 'exit'):
            print("Goodbye — thanks for using the Temperature Converter!")
            break
        if src not in ('c', 'f', 'k'):
            print("Please enter a valid unit: C, F or K.\n")
            continue

        # Read numeric value with validation
        val_str = input(f"Enter temperature value in {src.upper()}: ").strip()
        try:
            value = float(val_str)
        except ValueError:
            print("Please enter a valid number (e.g., 37, -5.2).\n")
            continue

        # Read destination unit
        dst = input("Enter destination unit (C/F/K): ").strip().lower()
        if dst not in ('c', 'f', 'k'):
            print("Please enter a valid unit: C, F or K.\n")
            continue

        # Perform conversion and show result rounded to 2 decimals
        try:
            result = convert(value, src, dst)
        except ValueError as e:
            print(e)
            continue

        print(f"{value} {src.upper()} -> {result:.2f} {dst.upper()}\n")

        # Ask if user wants another conversion
        again = input("Convert another? (y/n): ").strip().lower()
        if again != 'y':
            print("Okay — have a great day! Goodbye.")
            break


if __name__ == '__main__':
    main()
