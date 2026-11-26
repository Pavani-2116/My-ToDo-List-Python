# ============================================================
#  My To-Do List  -  A beginner-friendly Tkinter application
#  Data is stored in a JSON file (tasks.json) next to this script
# ============================================================

import json                                   # to save/load tasks in JSON format
import os                                     # to build the path of tasks.json
import tkinter as tk                          # the GUI library (built into Python)
from tkinter import messagebox, simpledialog  # pop-up windows

# ------------------------------------------------------------
# 1. GLOBAL VARIABLES AND SETTINGS
# ------------------------------------------------------------

# Save tasks.json in the same folder as this script,
# no matter where the terminal is currently open.
BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_FOLDER, "tasks.json")

# Purple theme colours
BG_COLOR = "#E6E6FA"       # light lavender (window background)
PURPLE = "#6A0DAD"         # main purple (heading, buttons)
DARK_PURPLE = "#4B0082"    # dark purple (button hover / text)
LIGHT_PURPLE = "#F3EEFB"   # very light purple (listbox background)
GREEN = "#2E8B57"          # completed tasks
GREY = "#8A8A8A"           # completed task text colour
WHITE = "#FFFFFF"

# This list holds all tasks. Each task is a dictionary:
#   {"title": "Buy milk", "completed": False}
tasks = []


# ------------------------------------------------------------
# 2. FILE HANDLING FUNCTIONS (save and load)
# ------------------------------------------------------------

def save_tasks():
    """Write the 'tasks' list into tasks.json."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError:
        messagebox.showerror("Error", "Could not save tasks to the file.")


def load_tasks():
    """Read tasks.json (if it exists) and fill the 'tasks' list."""
    global tasks
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []        # first run: no file yet, start with an empty list
    except json.JSONDecodeError:
        tasks = []        # file is empty or damaged, start fresh
        messagebox.showwarning("Warning", "Saved file was damaged. Starting with an empty list.")


# ------------------------------------------------------------
# 3. HELPER FUNCTIONS
# ------------------------------------------------------------

def get_selected():
    """Return the index (position) of the selected task, or None if nothing is selected."""
    selection = task_listbox.curselection()   # returns a tuple like (2,) or ()
    if len(selection) == 0:
        return None
    return selection[0]


def update_count():
    """Update the label that shows total and completed tasks."""
    total = len(tasks)
    done = 0
    for task in tasks:                 # for loop: count completed tasks
        if task["completed"]:
            done += 1
    pending = total - done
    count_label.config(text=f"Total: {total}   |   Completed: {done}   |   Pending: {pending}")


def update_complete_button():
    """Change the button text to 'Complete' or 'Undo' depending on the selected task."""
    index = get_selected()
    if index is not None and tasks[index]["completed"]:
        complete_button.config(text="↩ Undo")
    else:
        complete_button.config(text="✔ Complete")


def display_tasks(select_index=None):
    """Clear the Listbox and show every task again.
    Completed tasks get a tick and green/grey colour; pending tasks get a circle."""
    task_listbox.delete(0, tk.END)               # remove everything first

    for position, task in enumerate(tasks):      # position = 0, 1, 2 ...
        if task["completed"]:
            task_listbox.insert(tk.END, "  ✔  " + task["title"])
            task_listbox.itemconfig(position, fg=GREY)
        else:
            task_listbox.insert(tk.END, "  ○  " + task["title"])
            task_listbox.itemconfig(position, fg=DARK_PURPLE)

    # Re-select the same row so the user doesn't lose their place
    if select_index is not None and select_index < len(tasks):
        task_listbox.selection_set(select_index)
        task_listbox.see(select_index)

    update_count()
    update_complete_button()


# ------------------------------------------------------------
# 4. MAIN FEATURE FUNCTIONS (connected to the buttons)
# ------------------------------------------------------------

def add_task(event=None):
    """Add the text from the entry box as a new task.
    'event=None' lets this work for both the button click and the Enter key."""
    title = task_entry.get().strip()             # strip() removes extra spaces

    if title == "":
        messagebox.showwarning("Empty Task", "Please enter a task before adding.")
        return

    new_task = {"title": title, "completed": False}   # create a dictionary
    tasks.append(new_task)                            # add it to the list

    task_entry.delete(0, tk.END)                      # clear the entry box
    save_tasks()
    display_tasks(select_index=len(tasks) - 1)        # show and select the new task


def edit_task():
    """Let the user change the text of the selected task."""
    index = get_selected()
    if index is None:
        messagebox.showwarning("No Selection", "Please select a task to edit.")
        return

    old_title = tasks[index]["title"]
    new_title = simpledialog.askstring("Edit Task", "Change your task:",
                                       initialvalue=old_title, parent=window)

    if new_title is None:                        # user pressed Cancel
        return
    new_title = new_title.strip()
    if new_title == "":
        messagebox.showwarning("Empty Task", "Task cannot be empty.")
        return

    tasks[index]["title"] = new_title            # update the dictionary value
    save_tasks()
    display_tasks(select_index=index)


def delete_task():
    """Delete the selected task."""
    index = get_selected()
    if index is None:
        messagebox.showwarning("No Selection", "Please select a task to delete.")
        return

    tasks.pop(index)                             # remove from the list
    save_tasks()
    display_tasks()


def complete_task(event=None):
    """Toggle the selected task: pending -> completed, completed -> pending."""
    index = get_selected()
    if index is None:
        messagebox.showwarning("No Selection", "Please select a task first.")
        return

    # 'not' flips True to False and False to True
    tasks[index]["completed"] = not tasks[index]["completed"]
    save_tasks()
    display_tasks(select_index=index)


def clear_all():
    """Delete all tasks after asking for confirmation."""
    if len(tasks) == 0:
        messagebox.showinfo("Nothing to Clear", "Your task list is already empty.")
        return

    answer = messagebox.askyesno("Confirm", "Are you sure you want to delete ALL tasks?")
    if answer:                                   # True if user clicked Yes
        tasks.clear()                            # empty the list
        save_tasks()
        display_tasks()


# ------------------------------------------------------------
# 5. BUILDING THE WINDOW (GUI)
# ------------------------------------------------------------

window = tk.Tk()
window.title("My To-Do List")
window.geometry("520x680")
window.configure(bg=BG_COLOR)
window.resizable(False, False)

# --- Heading ---
heading_label = tk.Label(window, text="My To-Do List", font=("Segoe UI", 28, "bold"),
                         bg=BG_COLOR, fg=PURPLE)
heading_label.pack(pady=(20, 10))

# --- Entry row (text box + Add button) ---
entry_frame = tk.Frame(window, bg=BG_COLOR)
entry_frame.pack(pady=10)

task_entry = tk.Entry(entry_frame, font=("Segoe UI", 13), width=28,
                      relief="solid", bd=1, highlightthickness=2,
                      highlightbackground=PURPLE, highlightcolor=DARK_PURPLE)
task_entry.pack(side=tk.LEFT, padx=(0, 10), ipady=6)

add_button = tk.Button(entry_frame, text="Add Task", font=("Segoe UI", 11, "bold"),
                       bg=PURPLE, fg=WHITE, activebackground=DARK_PURPLE,
                       activeforeground=WHITE, relief="flat", cursor="hand2",
                       padx=12, pady=6, command=add_task)
add_button.pack(side=tk.LEFT)

# --- Listbox with scrollbar ---
list_frame = tk.Frame(window, bg=BG_COLOR)
list_frame.pack(pady=10)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(list_frame, font=("Segoe UI", 13), width=40, height=12,
                          bg=LIGHT_PURPLE, selectbackground=PURPLE,
                          selectforeground=WHITE, activestyle="none",
                          relief="solid", bd=1, highlightthickness=0,
                          exportselection=False,           # keep selection when clicking buttons
                          yscrollcommand=scrollbar.set)
task_listbox.pack(side=tk.LEFT)
scrollbar.config(command=task_listbox.yview)               # link scrollbar to listbox

# --- Task statistics label ---
count_label = tk.Label(window, text="", font=("Segoe UI", 11, "bold"),
                       bg=BG_COLOR, fg=DARK_PURPLE)
count_label.pack(pady=(5, 10))

# --- Buttons row 1: Edit, Complete/Undo ---
def make_button(parent, text, command, colour=PURPLE):
    """Small helper so every button has the same look (avoids repeating code)."""
    return tk.Button(parent, text=text, command=command, font=("Segoe UI", 11, "bold"),
                     bg=colour, fg=WHITE, activebackground=DARK_PURPLE,
                     activeforeground=WHITE, relief="flat", cursor="hand2",
                     width=14, pady=6)

button_frame = tk.Frame(window, bg=BG_COLOR)
button_frame.pack(pady=5)

edit_button = make_button(button_frame, "✎ Edit", edit_task)
edit_button.grid(row=0, column=0, padx=8, pady=6)

complete_button = make_button(button_frame, "✔ Complete", complete_task, colour=GREEN)
complete_button.grid(row=0, column=1, padx=8, pady=6)

delete_button = make_button(button_frame, "🗑 Delete", delete_task, colour="#C0392B")
delete_button.grid(row=1, column=0, padx=8, pady=6)

clear_button = make_button(button_frame, "Clear All", clear_all, colour="#7D3C98")
clear_button.grid(row=1, column=1, padx=8, pady=6)

# --- Keyboard and mouse shortcuts ---
task_entry.bind("<Return>", add_task)                         # Enter key adds a task
task_listbox.bind("<<ListboxSelect>>", lambda e: update_complete_button())
task_listbox.bind("<Double-Button-1>", complete_task)         # double-click toggles complete

# ------------------------------------------------------------
# 6. START THE APPLICATION
# ------------------------------------------------------------

load_tasks()               # read saved tasks from tasks.json
display_tasks()            # show them on screen
task_entry.focus()         # put the cursor in the entry box

window.mainloop()          # keep the window open and listening for events
