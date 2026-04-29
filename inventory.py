# Advanced Inventory Management System using Python Tkinter

import tkinter as tk
from tkinter import ttk, messagebox
import datetime

# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()
root.title("Advanced Inventory Management System")
root.geometry("850x600")
root.config(bg="#f4f6f9")

# ---------------- INVENTORY DATA ---------------- #

inventory = {}

# ---------------- FUNCTIONS ---------------- #

def add_item():
    item = item_entry.get().strip()
    category = category_entry.get().strip()
    quantity = quantity_entry.get().strip()
    price = price_entry.get().strip()

    if item == "" or category == "" or quantity == "" or price == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    if not quantity.isdigit():
        messagebox.showwarning("Error", "Quantity must be a number")
        return

    try:
        price = float(price)
    except:
        messagebox.showwarning("Error", "Price must be numeric")
        return

    quantity = int(quantity)
    total = quantity * price
    date = datetime.datetime.now().strftime("%d-%m-%Y")

    inventory[item] = {
        "Category": category,
        "Quantity": quantity,
        "Price": price,
        "Total": total,
        "Date": date
    }

    update_table()
    clear_fields()

    messagebox.showinfo("Success", "Item Added Successfully")


def update_item():
    item = item_entry.get().strip()

    if item not in inventory:
        messagebox.showwarning("Not Found", "Item not found")
        return

    category = category_entry.get().strip()
    quantity = quantity_entry.get().strip()
    price = price_entry.get().strip()

    if category == "" or quantity == "" or price == "":
        messagebox.showwarning("Input Error", "Fill all fields")
        return

    if not quantity.isdigit():
        messagebox.showwarning("Error", "Quantity must be numeric")
        return

    try:
        price = float(price)
    except:
        messagebox.showwarning("Error", "Price must be numeric")
        return

    quantity = int(quantity)
    total = quantity * price
    date = datetime.datetime.now().strftime("%d-%m-%Y")

    inventory[item] = {
        "Category": category,
        "Quantity": quantity,
        "Price": price,
        "Total": total,
        "Date": date
    }

    update_table()
    clear_fields()

    messagebox.showinfo("Updated", "Item Updated Successfully")


def delete_item():
    item = item_entry.get().strip()

    if item in inventory:
        del inventory[item]
        update_table()
        clear_fields()
        messagebox.showinfo("Deleted", "Item Removed Successfully")
    else:
        messagebox.showwarning("Error", "Item not found")


def search_item():
    item = search_entry.get().strip()

    if item in inventory:
        data = inventory[item]

        item_entry.delete(0, tk.END)
        item_entry.insert(0, item)

        category_entry.delete(0, tk.END)
        category_entry.insert(0, data["Category"])

        quantity_entry.delete(0, tk.END)
        quantity_entry.insert(0, data["Quantity"])

        price_entry.delete(0, tk.END)
        price_entry.insert(0, data["Price"])

    else:
        messagebox.showwarning("Not Found", "Item not available")


def clear_fields():
    item_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


def update_table():

    for row in table.get_children():
        table.delete(row)

    for item, details in inventory.items():

        if details["Quantity"] < 5:
            status = "Low Stock"
        else:
            status = "Available"

        table.insert("", tk.END, values=(
            item,
            details["Category"],
            details["Quantity"],
            details["Price"],
            details["Total"],
            details["Date"],
            status
        ))

    update_summary()


def update_summary():

    total_items = len(inventory)
    total_quantity = sum(item["Quantity"] for item in inventory.values())
    total_value = sum(item["Total"] for item in inventory.values())

    summary_label.config(
        text=f"Total Products: {total_items}     "
             f"Total Quantity: {total_quantity}     "
             f"Inventory Value: ₹{total_value:.2f}"
    )

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="Inventory Management System",
    font=("Arial", 22, "bold"),
    bg="#f4f6f9",
    fg="#222"
)
title.pack(pady=10)

# ---------------- FORM FRAME ---------------- #

form_frame = tk.Frame(root, bg="white", bd=2, relief=tk.RIDGE)
form_frame.pack(pady=10, padx=15, fill="x")

# Labels and Entries

tk.Label(form_frame, text="Item Name", bg="white", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)
item_entry = tk.Entry(form_frame, font=("Arial", 11))
item_entry.grid(row=0, column=1)

tk.Label(form_frame, text="Category", bg="white", font=("Arial", 11)).grid(row=0, column=2)
category_entry = tk.Entry(form_frame, font=("Arial", 11))
category_entry.grid(row=0, column=3)

tk.Label(form_frame, text="Quantity", bg="white", font=("Arial", 11)).grid(row=1, column=0)
quantity_entry = tk.Entry(form_frame, font=("Arial", 11))
quantity_entry.grid(row=1, column=1)

tk.Label(form_frame, text="Price", bg="white", font=("Arial", 11)).grid(row=1, column=2)
price_entry = tk.Entry(form_frame, font=("Arial", 11))
price_entry.grid(row=1, column=3)

# ---------------- BUTTONS ---------------- #

button_frame = tk.Frame(root, bg="#f4f6f9")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Item",
    bg="#28a745",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15,
    command=add_item
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Update Item",
    bg="#007bff",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15,
    command=update_item
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Delete Item",
    bg="#dc3545",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15,
    command=delete_item
).grid(row=0, column=2, padx=10)

# ---------------- SEARCH ---------------- #

search_frame = tk.Frame(root, bg="#f4f6f9")
search_frame.pack()

search_entry = tk.Entry(search_frame, font=("Arial", 11), width=30)
search_entry.grid(row=0, column=0, padx=10)

tk.Button(
    search_frame,
    text="Search",
    bg="#6f42c1",
    fg="white",
    font=("Arial", 10, "bold"),
    command=search_item
).grid(row=0, column=1)

# ---------------- TABLE ---------------- #

table_frame = tk.Frame(root)
table_frame.pack(pady=15)

columns = (
    "Item",
    "Category",
    "Quantity",
    "Price",
    "Total",
    "Date",
    "Status"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=110)

table.pack()

# ---------------- SUMMARY ---------------- #

summary_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#f4f6f9",
    fg="#333"
)

summary_label.pack(pady=10)

# ---------------- RUN APPLICATION ---------------- #

root.mainloop()