import customtkinter as ctk
from tkinter import messagebox

# Appearance
ctk.set_appearance_mode("dark")       # dark / light
ctk.set_default_color_theme("blue")   # blue, green, dark-blue

# App Window
app = ctk.CTk()
app.title("Modern To-Do App")
app.geometry("420x520")

# Heading
title = ctk.CTkLabel(
    app,
    text="📝 My Tasks",
    font=("Segoe UI", 24, "bold")
)
title.pack(pady=20)

# Entry
task_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter your task...",
    width=300,
    height=40,
    font=("Segoe UI", 14)
)
task_entry.pack(pady=10)

# Task List
task_list = ctk.CTkTextbox(
    app,
    width=320,
    height=250,
    font=("Segoe UI", 13),
    state="disabled"
)
task_list.pack(pady=15)

# Functions
def add_task():
    task = task_entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        task_list.configure(state="normal")
        task_list.insert("end", f"• {task}\n")
        task_list.configure(state="disabled")
        task_entry.delete(0, "end")

def clear_tasks():
    task_list.configure(state="normal")
    task_list.delete("1.0", "end")
    task_list.configure(state="disabled")

# Buttons
add_btn = ctk.CTkButton(
    app,
    text="➕ Add Task",
    width=200,
    height=40,
    command=add_task
)
add_btn.pack(pady=8)

clear_btn = ctk.CTkButton(
    app,
    text="🗑 Clear All",
    width=200,
    height=40,
    fg_color="red",
    hover_color="#b30000",
    command=clear_tasks
)
clear_btn.pack(pady=8)

# Run App
app.mainloop()