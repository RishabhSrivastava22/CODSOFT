from tkinter import *
from tkinter import messagebox
import os

# File to store tasks
file = "tasks.txt"

# Load saved tasks
def load_tasks():
    if os.path.exists(file):
        f = open(file, "r")
        for task in f.readlines():
            listbox.insert(END, task.strip())
        f.close()

# Save all tasks
def save_tasks():
    f = open(file, "w")
    tasks = listbox.get(0, END)
    for task in tasks:
        f.write(task + "\n")
    f.close()

# Add a new task
def add_task():
    task = entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        listbox.insert(END, task)
        entry.delete(0, END)
        save_tasks()

# Delete selected task
def delete_task():
    try:
        i = listbox.curselection()[0]
        listbox.delete(i)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task")

# Mark task as completed
def complete_task():
    try:
        i = listbox.curselection()[0]
        task = listbox.get(i)

        if not task.startswith("✔ "):
            listbox.delete(i)
            listbox.insert(i, "✔ " + task)

        save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task")

# Clear all tasks
def clear_tasks():
    ans = messagebox.askyesno("Clear", "Delete all tasks?")

    if ans:
        listbox.delete(0, END)
        save_tasks()

# Main window
root = Tk()
root.title("To Do List")
root.geometry("550x600")
root.configure(bg="lightblue")

title = Label(
    root,
    text="TO DO LIST",
    font=("Arial", 22, "bold"),
    bg="lightblue"
)
title.pack(pady=15)

# Task input box
entry = Entry(
    root,
    width=35,
    font=("Arial", 14)
)
entry.pack(pady=10)

Button(
    root,
    text="Add Task",
    bg="green",
    fg="yellow",
    width=18,
    command=add_task
).pack(pady=5)

# List of tasks
listbox = Listbox(
    root,
    width=45,
    height=15,
    font=("Arial", 13),
    selectbackground="white"
)
listbox.pack(pady=15)

Button(
    root,
    text="Complete Task",
    bg="blue",
    fg="white",
    width=18,
    command=complete_task
).pack(pady=5)

Button(
    root,
    text="Delete Task",
    bg="red",
    fg="white",
    width=18,
    command=delete_task
).pack(pady=5)

Button(
    root,
    text="Clear All",
    bg="orange",
    fg="white",
    width=18,
    command=clear_tasks
).pack(pady=5)

# Load previous tasks
load_tasks()

# Keep the window running
root.mainloop()