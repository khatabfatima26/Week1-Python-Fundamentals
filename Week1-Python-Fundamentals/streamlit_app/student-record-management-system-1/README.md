# Student Record Management System

This is a Streamlit web application designed for managing student records. It provides functionalities to add, update, view, and delete student information efficiently.

## Features

- **Home Page**: Displays the title, description, and total count of students.
- **Add Student**: A form to add new students with input validation for Student ID, Name, Age, Grade, and Email.
- **View Students**: Displays all student records in a table format. If no records are present, a message is shown.
- **Search Student**: Allows searching for a student by Student ID, displaying the matching record or a "not found" message.
- **Update Student**: Enables selecting a student by ID, editing their information, and saving changes.
- **Delete Student**: Allows selecting a student to delete with a confirmation prompt and success message upon deletion.
- **Session Management**: Utilizes `st.session_state` to manage data in memory during the session.
- **Data Persistence**: Loads student data from a JSON file at startup and saves any changes back to the same file.
- **Input Validation**: Ensures unique IDs, valid age, proper email format, and non-empty names.
- **User Notifications**: Uses `st.success()` for success messages and `st.error()` for error notifications.

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```
   cd student-record-management-system
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the application:
   ```
   streamlit run app.py
   ```

## Usage Guidelines

- Open the application in your web browser.
- Use the sidebar to navigate between different functionalities.
- Follow the prompts to add, update, view, or delete student records.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License - see the LICENSE file for details.