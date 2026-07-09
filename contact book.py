#import required libraries
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import csv
import os

#csv file used to store contacts
file = "contacts.csv"

# Create file if it does not exist
if not os.path.exists(file):
    f = open(file, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["Name", "Phone", "Email", "Address"])
    f.close()

#clear all inputs fields
def clear():
    name_var.set("")
    phone_var.set("")
    email_var.set("")
    address_var.set("")

def show_contacts():
    contact_table.delete(*contact_table.get_children())

    f = open(file, "r")
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        contact_table.insert("", END, values=row)

    f.close()

# add new contacts to the csv file
def add_contact():
    if name_var.get() == "" or phone_var.get() == "":
        messagebox.showerror("Error", "Enter Name and Phone")
        return

    f = open(file, "a", newline="")
    writer = csv.writer(f)
    writer.writerow([
        name_var.get(),
        phone_var.get(),
        email_var.get(),
        address_var.get()
    ])
    f.close()

    show_contacts()
    clear()

# search contact using name or phone number 
def search_contact():
    text = search_var.get().lower()

    contact_table.delete(*contact_table.get_children())

    f = open(file, "r")
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        if text in row[0].lower() or text in row[1]:
            contact_table.insert("", END, values=row)

    f.close()

def select_contact(event):
    selected = contact_table.focus()

    if selected == "":
        return

    values = contact_table.item(selected, "values")

    name_var.set(values[0])
    phone_var.set(values[1])
    email_var.set(values[2])
    address_var.set(values[3])

def update_contact():
    selected = contact_table.focus()

    if selected == "":
        messagebox.showerror("Error", "Select a contact")
        return

    rows = []

    f = open(file, "r")
    reader = csv.reader(f)

    for row in reader:
        rows.append(row)

    f.close()

    index = contact_table.index(selected) + 1

    rows[index] = [
        name_var.get(),
        phone_var.get(),
        email_var.get(),
        address_var.get()
    ]

    f = open(file, "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    show_contacts()
    clear()

def delete_contact():
    selected = contact_table.focus()

    if selected == "":
        messagebox.showerror("Error", "Select a contact")
        return

    rows = []

    f = open(file, "r")
    reader = csv.reader(f)

    for row in reader:
        rows.append(row)

    f.close()

    index = contact_table.index(selected) + 1
    rows.pop(index)

    f = open(file, "w", newline="")
    writer = csv.writer(f)
    writer.writerows(rows)
    f.close()

    show_contacts()
    clear()

root = Tk()
root.title("Contact Book")
root.geometry("820x600")

name_var = StringVar()
phone_var = StringVar()
email_var = StringVar()
address_var = StringVar()
search_var = StringVar()

Label(root, text="Contact Book", font=("Arial", 18, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack()

Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
Entry(frame, textvariable=name_var, width=30).grid(row=0, column=1)

Label(frame, text="Phone").grid(row=1, column=0, padx=5, pady=5)
Entry(frame, textvariable=phone_var, width=30).grid(row=1, column=1)

Label(frame, text="Email").grid(row=2, column=0, padx=5, pady=5)
Entry(frame, textvariable=email_var, width=30).grid(row=2, column=1)

Label(frame, text="Address").grid(row=3, column=0, padx=5, pady=5)
Entry(frame, textvariable=address_var, width=30).grid(row=3, column=1)

Button(frame, text="Add", width=12, command=add_contact).grid(row=0, column=2, padx=10)
Button(frame, text="Update", width=12, command=update_contact).grid(row=1, column=2)
Button(frame, text="Delete", width=12, command=delete_contact).grid(row=2, column=2)
Button(frame, text="Clear", width=12, command=clear).grid(row=3, column=2)

search_frame = Frame(root)
search_frame.pack(pady=10)

Entry(search_frame, textvariable=search_var, width=30).pack(side=LEFT, padx=5)
Button(search_frame, text="Search", command=search_contact).pack(side=LEFT)
Button(search_frame, text="Show All", command=show_contacts).pack(side=LEFT, padx=5)

columns = ("Name", "Phone", "Email", "Address")

contact_table = ttk.Treeview(root, columns=columns, show="headings", height=15)

for col in columns:
    contact_table.heading(col, text=col)
    contact_table.column(col, width=180)

contact_table.pack(padx=10, pady=10)

contact_table.bind("<<TreeviewSelect>>", select_contact)

show_contacts()

root.mainloop()
