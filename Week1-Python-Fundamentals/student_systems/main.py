"""Student Record Management System

Menu-driven console application that stores student records in a dictionary.
Supports add, view, search, update, delete, save, and load from JSON.
"""

import json
import os

# Store the JSON file path so the program knows where to read and write records.
STUDENTS_FILE = os.path.join(os.path.dirname(__file__), "students.json")


def load_students():
    """Load student records from the JSON file if it exists."""
    # If the file does not exist yet, start with an empty dictionary.
    if not os.path.exists(STUDENTS_FILE):
        return {}

    try:
        # Open the JSON file and read all saved student records.
        with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not load students.json. Starting with an empty record.")
        return {}


def save_students(students):
    """Save the student dictionary to the JSON file."""
    try:
        # Write the current student records back to the JSON file.
        with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=4)
    except IOError:
        print("Error: Could not save student data.")


def validate_email(email):
    """Return True if the email looks valid."""
    return "@" in email and "." in email and email.index("@") < email.rindex(".")


def get_student_input():
    """Prompt the user for student details and validate inputs."""
    # Get the student's ID first so we can identify the record.
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return None

    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return None

    age_input = input("Enter student age: ").strip()
    try:
        age = int(age_input)
        if age <= 0:
            print("Age must be a positive number.")
            return None
    except ValueError:
        print("Age must be a whole number.")
        return None

    grade = input("Enter student grade: ").strip()
    if not grade:
        print("Grade cannot be empty.")
        return None

    email = input("Enter student email: ").strip()
    if not validate_email(email):
        print("Please enter a valid email address.")
        return None

    return {
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade,
        "email": email,
    }


def add_student(students):
    """Add a new student to the records."""
    # Collect the entered data first, then check if the ID already exists.
    student = get_student_input()
    if student is None:
        return

    if student["id"] in students:
        print(f"Student ID {student['id']} already exists.")
        return

    students[student["id"]] = {
        "name": student["name"],
        "age": student["age"],
        "grade": student["grade"],
        "email": student["email"],
    }
    save_students(students)
    print(f"Student {student['name']} has been added.")


def view_students(students):
    """Display all students in a table format."""
    if not students:
        print("No student records available.")
        return

    print("\n{:<10} {:<20} {:<5} {:<10} {:<30}".format("ID", "Name", "Age", "Grade", "Email"))
    print("-" * 75)
    for student_id, details in students.items():
        print(
            "{:<10} {:<20} {:<5} {:<10} {:<30}".format(
                student_id,
                details["name"],
                details["age"],
                details["grade"],
                details["email"],
            )
        )
    print()


def search_student(students):
    """Search for a student by ID and display their record."""
    student_id = input("Enter student ID to search: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    student = students.get(student_id)
    if student is None:
        print(f"Student ID {student_id} not found.")
        return

    print("\nStudent found:")
    print(f"ID: {student_id}")
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Grade: {student['grade']}")
    print(f"Email: {student['email']}")
    print()


def update_student(students):
    """Update existing student details by ID."""
    student_id = input("Enter student ID to update: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    if student_id not in students:
        print(f"Student ID {student_id} not found.")
        return

    print("Enter new details. Press Enter to keep current value.")
    current = students[student_id]

    name = input(f"Student name [{current['name']}]: ").strip()
    if not name:
        name = current["name"]

    age_input = input(f"Student age [{current['age']}]: ").strip()
    if age_input:
        try:
            age = int(age_input)
            if age <= 0:
                print("Age must be a positive number.")
                return
        except ValueError:
            print("Age must be a whole number.")
            return
    else:
        age = current["age"]

    grade = input(f"Student grade [{current['grade']}]: ").strip()
    if not grade:
        grade = current["grade"]

    email = input(f"Student email [{current['email']}]: ").strip()
    if not email:
        email = current["email"]
    elif not validate_email(email):
        print("Please enter a valid email address.")
        return

    students[student_id] = {
        "name": name,
        "age": age,
        "grade": grade,
        "email": email,
    }
    save_students(students)
    print(f"Student ID {student_id} has been updated.")


def delete_student(students):
    """Delete a student record by ID."""
    student_id = input("Enter student ID to delete: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    if student_id in students:
        del students[student_id]
        save_students(students)
        print(f"Student ID {student_id} has been deleted.")
    else:
        print(f"Student ID {student_id} not found.")


def print_menu():
    """Display menu options."""
    print("\nStudent Record Management System")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student by ID")
    print("4. Update student by ID")
    print("5. Delete student by ID")
    print("6. Exit")


def main():
    # Load all saved records before the menu starts.
    students = load_students()

    # Keep the program running until the user chooses to exit.
    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        try:
            option = int(choice)
        except ValueError:
            print("Please enter a valid option number.")
            continue

        if option == 1:
            add_student(students)
        elif option == 2:
            view_students(students)
        elif option == 3:
            search_student(students)
        elif option == 4:
            update_student(students)
        elif option == 5:
            delete_student(students)
        elif option == 6:
            print("Goodbye — student records are saved.")
            break
        else:
            print("Please choose a number between 1 and 6.")


if __name__ == "__main__":
    main()
