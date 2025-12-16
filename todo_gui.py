import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x450")

# Heading
tk.Label(root, text="My To-Do List", font=("Arial", 18)).pack(pady=10)

# Entry box
task_entry = tk.Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=10)

# Listbox
task_list = tk.Listbox(root, width=40, height=12)
task_list.pack(pady=10)

# Functions
def add_task():
    task = task_entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    try:
        task_list.delete(task_list.curselection())
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

# Buttons
tk.Button(root, text="Add Task", width=15, command=add_task).pack(pady=5)
tk.Button(root, text="Delete Task", width=15, command=delete_task).pack(pady=5)

# Run app
root.mainloop()