# 📝 My To-Do List Application

## 📌 Project Overview

My To-Do List is a simple and user-friendly desktop application developed using Python and Tkinter. It helps users organize their daily tasks, track their progress, and manage completed and pending tasks efficiently.

The application provides an interactive graphical user interface (GUI) with a purple theme. It uses JSON file handling to store tasks permanently, so users can access their saved tasks even after closing and reopening the application.

## ✨ Features

- **Add Tasks:** Add new tasks to your to-do list.
- **Edit Tasks:** Modify existing task descriptions.
- **Delete Tasks:** Remove individual tasks.
- **Complete Tasks:** Mark tasks as completed or undo them.
- **Clear All:** Delete all tasks with confirmation.
- **Task Statistics:** Display total, completed, and pending tasks.
- **Data Persistence:** Automatically save tasks in a JSON file.
- **Keyboard Shortcuts:** Press Enter to add a task and double-click a task to mark it as completed.
- **User-Friendly Interface:** Simple GUI with a purple color theme.

## 🛠️ Technologies Used

- **Python:** Main programming language.
- **Tkinter:** Used to create the graphical user interface.
- **JSON:** Used to store and retrieve task information.
- **OS Module:** Used to manage file paths.

## 📂 Project Structure

```text
My-To-Do-List/
│
├── todo.py
├── tasks.json
└── README.md
```

**Note:** `tasks.json` is automatically created when tasks are saved for the first time.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-link>
```

### Step 2: Navigate to the Project Folder

```bash
cd My-To-Do-List
```

### Step 3: Run the Application

```bash
python todo.py
```

The application window will open, and you can start managing your daily tasks.

## 📖 How to Use

1. Enter a task in the input field.
2. Click the **Add Task** button to add it.
3. Select a task and click **Edit** to modify it.
4. Select a task and click **Complete** to mark it as completed.
5. Click **Undo** to move a completed task back to pending.
6. Select a task and click **Delete** to remove it.
7. Click **Clear All** to remove all tasks after confirmation.

## 💾 Data Storage

The application uses a JSON file named `tasks.json` to store task details.

Each task is stored as a dictionary containing:

```json
{
    "title": "Complete Python Practice",
    "completed": false
}
```

The application automatically loads saved tasks when it starts and updates the JSON file whenever tasks are added, edited, completed, or deleted.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming fundamentals.
- Functions and conditional statements.
- Lists and dictionaries.
- File handling using JSON.
- Exception handling.
- GUI development using Tkinter.
- Event handling and keyboard bindings.
- Building a simple desktop application.

## 👩‍💻 Author

**Pavani Mada**

- GitHub: https://github.com/Pavani-2116

## 📄 License

This project is created for learning and educational purposes.
