# To-Do-App-Python

A simple and user-friendly to-do list application built with Python and Tkinter. This app allows you to manage your daily tasks efficiently with a graphical user interface.


## Features

- **Add Tasks**: Easily add new tasks to your to-do list
- **Mark as Done**: Mark tasks as completed
- **Delete Tasks**: Remove individual tasks from your list
- **Clear All**: Clear all tasks at once with a confirmation dialog
- **Persistent Storage**: Tasks are automatically saved to `tasks.txt` and loaded when the app starts
- **Clean UI**: Modern and intuitive interface with color-coded buttons


## Requirements

- Python 3.6 or higher
- Tkinter (usually comes bundled with Python)


## Installation

1. Clone or download this repository
2. Ensure you have Python installed on your system
3. No additional packages need to be installed (Tkinter is included with Python)


## Usage

1. Navigate to the project directory in your terminal
2. Run the application:
```bash
python main.py
```


3. **Adding a Task**:
   - Type your task in the input field
   - Click the "Add Task" button or press Enter


4. **Marking a Task as Done**:
   - Select a task from the list
   - Click the "Mark as Done" button


5. **Deleting a Task**:
   - Select a task from the list
   - Click the "Delete Task" button


6. **Clearing All Tasks**:
   - Click the "Clear All" button
   - Confirm when prompted


## File Structure

- `main.py` - Main application file
- `README.md` - Project documentation
- `tasks.txt` - Automatically generated file storing tasks


## Notes

- Tasks are saved automatically when you add, delete, or mark them as done
- The app will create a `tasks.txt` file in the same directory to persist your tasks
- All tasks are displayed with their current status (Pending or Done)
