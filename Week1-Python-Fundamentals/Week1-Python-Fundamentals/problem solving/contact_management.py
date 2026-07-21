"""Simple Contact Manager

Beginner-friendly contact manager using a dictionary. Supports adding,
viewing, searching, and deleting contacts. Includes input validation,
comments explaining each part, clear prompts, and loops for repeated use.
"""


def add_contact(contacts):
    """Add a new contact to the contacts dictionary."""
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter phone number: ").strip()
    if not phone:
        print("Phone number cannot be empty.")
        return

    contacts[name] = phone
    print(f"Contact '{name}' added successfully.")


def view_contacts(contacts):
    """Display all contacts stored in the dictionary."""
    if not contacts:
        print("No contacts found.")
        return

    print("\nContact list:")
    for name, phone in contacts.items():
        print(f"Name: {name}, Phone: {phone}")
    print()


def search_contact(contacts):
    """Search for a contact by name."""
    name = input("Enter name to search: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    if name in contacts:
        print(f"Found: Name: {name}, Phone: {contacts[name]}")
    else:
        print(f"Contact '{name}' not found.")


def delete_contact(contacts):
    """Delete a contact by name."""
    name = input("Enter name to delete: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted.")
    else:
        print(f"Contact '{name}' not found.")


def print_menu():
    """Print the contact manager menu options."""
    print("\nContact Manager Menu")
    print("1. Add contact")
    print("2. View contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")


def main():
    contacts = {}
    print("Welcome to the Simple Contact Manager!")
    print("Use the menu to add, view, search, or delete contacts.")

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        try:
            option = int(choice)
        except ValueError:
            print("Please enter a valid number between 1 and 5.")
            continue

        if option == 1:
            add_contact(contacts)
        elif option == 2:
            view_contacts(contacts)
        elif option == 3:
            search_contact(contacts)
        elif option == 4:
            delete_contact(contacts)
        elif option == 5:
            print("Goodbye — thanks for using the Contact Manager!")
            break
        else:
            print("Please choose a valid option between 1 and 5.")


if __name__ == "__main__":
    main()
