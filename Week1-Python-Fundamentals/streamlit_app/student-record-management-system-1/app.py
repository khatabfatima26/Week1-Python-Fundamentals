import json
from pathlib import Path

import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------
# Section 1: Shared JSON file path
# ---------------------------------------------------------------------
# This app stores and reads student records from a shared JSON file so
# the console application and Streamlit app stay in sync.
BASE_DIR = Path(__file__).resolve().parents[2]
JSON_PATH = BASE_DIR / "student_system" / "students.json"

# ---------------------------------------------------------------------
# Section 2: Data load/save helpers
# ---------------------------------------------------------------------
def load_data():
    """Load all student records from the shared JSON file."""
    if JSON_PATH.exists():
        with open(JSON_PATH, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

def save_data(students):
    """Save all student records to the shared JSON file."""
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(JSON_PATH, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

# ---------------------------------------------------------------------
# Section 3: Validation helpers
# ---------------------------------------------------------------------
def is_unique_id(student_id, students):
    """Return True only if the Student ID is unique."""
    return all(student["id"] != student_id for student in students)

def is_valid_email(email):
    """Validate email format: must contain '@'."""
    return "@" in email

def is_valid_age(age):
    """Age must be between 1 and 120."""
    return 1 <= age <= 120

def is_valid_name(name):
    """Name must not be empty."""
    return name.strip() != ""

# ---------------------------------------------------------------------
# Section 4: Initialize session state
# ---------------------------------------------------------------------
if "students" not in st.session_state:
    st.session_state.students = load_data()

# ---------------------------------------------------------------------
# Section 5: Streamlit page setup
# ---------------------------------------------------------------------
st.set_page_config(page_title="Student Record Management System", layout="wide")

# Sidebar navigation
st.sidebar.title("📚 Student Record Management System")
page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "➕ Add Student",
        "📋 View Students",
        "🔍 Search Student",
        "✏️ Update Student",
        "🗑️ Delete Student",
    ],
)

# ---------------------------------------------------------------------
# Section 6: Home page
# ---------------------------------------------------------------------
if page == "🏠 Home":
    st.title("🏠 Home")
    st.markdown("Welcome to the Student Record Management System. Manage student records efficiently and professionally.")
    st.metric("Total Students", len(st.session_state.students))

# ---------------------------------------------------------------------
# Section 7: Add Student page
# ---------------------------------------------------------------------
elif page == "➕ Add Student":
    st.title("➕ Add Student")
    st.markdown("Fill in the form below to add a new student record.")

    with st.form(key="add_student_form"):
        student_id = st.text_input("🎓 Student ID")
        name = st.text_input("👤 Name")
        age = st.number_input("🎂 Age", min_value=1, max_value=120, value=18)
        grade = st.text_input("🏅 Grade")
        email = st.text_input("📧 Email")
        submitted = st.form_submit_button("Add Student")

    if submitted:
        if not student_id.strip():
            st.error("Student ID is required.")
        elif not is_valid_name(name):
            st.error("Name cannot be empty.")
        elif not grade.strip():
            st.error("Grade is required.")
        elif not email.strip():
            st.error("Email is required.")
        elif not is_unique_id(student_id.strip(), st.session_state.students):
            st.error("Student ID must be unique.")
        elif not is_valid_age(int(age)):
            st.error("Age must be a number between 1 and 120.")
        elif not is_valid_email(email.strip()):
            st.error("Email must contain '@'.")
        else:
            new_student = {
                "id": student_id.strip(),
                "name": name.strip(),
                "age": int(age),
                "grade": grade.strip(),
                "email": email.strip(),
            }
            st.session_state.students.append(new_student)
            save_data(st.session_state.students)
            st.success("✅ Student added successfully!")

# ---------------------------------------------------------------------
# Section 8: View Students page
# ---------------------------------------------------------------------
elif page == "📋 View Students":
    st.title("📋 View Students")
    st.markdown("All saved student records are shown below.")

    if st.session_state.students:
        df = pd.DataFrame(st.session_state.students)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No students found.")

# ---------------------------------------------------------------------
# Section 9: Search Student page
# ---------------------------------------------------------------------
elif page == "🔍 Search Student":
    st.title("🔍 Search Student")
    st.markdown("Search and view a student by Student ID.")

    search_id = st.text_input("Enter Student ID")
    if st.button("Search"):
        match = next(
            (student for student in st.session_state.students if student["id"] == search_id.strip()),
            None,
        )

        if match:
            st.success("✅ Student found.")
            st.dataframe(pd.DataFrame([match]), use_container_width=True)
        else:
            st.error("❌ Student not found.")

# ---------------------------------------------------------------------
# Section 10: Update Student page
# ---------------------------------------------------------------------
elif page == "✏️ Update Student":
    st.title("✏️ Update Student")
    st.markdown("Select a student and modify their information.")

    student_ids = [student["id"] for student in st.session_state.students]

    if not student_ids:
        st.warning("No students available to update.")
    else:
        selected_id = st.selectbox("Select Student ID", options=student_ids)

        student = next((item for item in st.session_state.students if item["id"] == selected_id), None)

        if student:
            with st.form(key="update_student_form"):
                updated_name = st.text_input("👤 Name", value=student["name"])
                updated_age = st.number_input("🎂 Age", min_value=1, max_value=120, value=int(student["age"]))
                updated_grade = st.text_input("🏅 Grade", value=student["grade"])
                updated_email = st.text_input("📧 Email", value=student["email"])
                submit_update = st.form_submit_button("Save Changes")

            if submit_update:
                if not is_valid_name(updated_name):
                    st.error("Name cannot be empty.")
                elif not updated_grade.strip():
                    st.error("Grade is required.")
                elif not updated_email.strip():
                    st.error("Email is required.")
                elif not is_valid_age(int(updated_age)):
                    st.error("Age must be a number between 1 and 120.")
                elif not is_valid_email(updated_email.strip()):
                    st.error("Email must contain '@'.")
                else:
                    student["name"] = updated_name.strip()
                    student["age"] = int(updated_age)
                    student["grade"] = updated_grade.strip()
                    student["email"] = updated_email.strip()
                    save_data(st.session_state.students)
                    st.success("✅ Student updated successfully!")

# ---------------------------------------------------------------------
# Section 11: Delete Student page
# ---------------------------------------------------------------------
elif page == "🗑️ Delete Student":
    st.title("🗑️ Delete Student")
    st.markdown("Select a student and confirm deletion.")

    student_ids = [student["id"] for student in st.session_state.students]

    if not student_ids:
        st.warning("No students available to delete.")
    else:
        selected_id = st.selectbox("Select Student ID", options=student_ids)
        student = next((item for item in st.session_state.students if item["id"] == selected_id), None)

        if student:
            st.warning(f"Are you sure you want to delete student: {student['name']} ({student['id']})?")
            if st.button("Confirm Delete"):
                st.session_state.students = [item for item in st.session_state.students if item["id"] != selected_id]
                save_data(st.session_state.students)
                st.success("✅ Student deleted successfully!")
                