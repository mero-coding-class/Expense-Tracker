import tkinter as tk
from tkinter import messagebox

# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("Expense Tracker")
window.geometry("1920x1080")
# window.state("zoomed")   # Full screen on Windows & Linux

window.config(bg="#f4f6f8")
window.resizable(False, False)

expenses = []
expense_data = []

# ---------------- FUNCTIONS ----------------
def add_expense():
    date = date_entry.get().strip()
    desc = desc_entry.get().strip()
    amount = amount_entry.get().strip()

    if not date or not desc or not amount:
        messagebox.showwarning("Missing Data", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Invalid Amount", "Amount must be a number")
        return

    expense_text = f"{date} | {desc} | Rs {amount:.2f}"
    expense_data.append(amount)

    if listbox_visible:
        listbox.insert(tk.END, expense_text)

    expenses.append(expense_text)
    update_total()

    date_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def update_total():
    total_label.config(text=f"Total: Rs {sum(expense_data):.2f}")

def toggle_view():
    global listbox_visible
    if listbox_visible:
        listbox_frame.pack_forget()
        view_btn.config(text="View Expenses")
        listbox_visible = False
    else:
        listbox_frame.pack(pady=10)
        listbox.delete(0, tk.END)
        for e in expenses:
            listbox.insert(tk.END, e)
        view_btn.config(text="Hide Expenses")
        listbox_visible = True

def delete_expense():
    selected = listbox.curselection()
    if not selected:
        messagebox.showinfo("No Selection", "Select an expense to delete")
        return

    index = selected[0]
    listbox.delete(index)
    expenses.pop(index)
    expense_data.pop(index)
    update_total()

def clear_all():
    if messagebox.askyesno("Confirm", "Delete all expenses?"):
        expenses.clear()
        expense_data.clear()
        listbox.delete(0, tk.END)
        update_total()

# ---------------- UI ----------------

# Header
header = tk.Label(window, text="💰 Expense Tracker",
                  font=("Arial", 20, "bold"),
                  bg="#f4f6f8")
header.pack(pady=15)

# Card Frame
card = tk.Frame(window, bg="white", padx=20, pady=20)
card.pack(pady=10)

# Inputs
tk.Label(card, text="Date", bg="white").grid(row=0, column=0, sticky="w")
date_entry = tk.Entry(card, width=30)
date_entry.grid(row=1, column=0, pady=5)

tk.Label(card, text="Description", bg="white").grid(row=2, column=0, sticky="w")
desc_entry = tk.Entry(card, width=30)
desc_entry.grid(row=3, column=0, pady=5)

tk.Label(card, text="Amount (Rs)", bg="white").grid(row=4, column=0, sticky="w")
amount_entry = tk.Entry(card, width=30)
amount_entry.grid(row=5, column=0, pady=5)

# Add Button
tk.Button(card, text="Add Expense",
          bg="#4CAF50", fg="white",
          width=20, command=add_expense).grid(row=6, column=0, pady=15)

# Total
total_label = tk.Label(window, text="Total: Rs 0.00",
                       font=("Arial", 14, "bold"),
                       bg="#f4f6f8")
total_label.pack(pady=10)

# Buttons
btn_frame = tk.Frame(window, bg="#f4f6f8")
btn_frame.pack()

view_btn = tk.Button(btn_frame, text="View Expenses",
                     width=15, command=toggle_view)
view_btn.grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Clear All",
          width=15, command=clear_all).grid(row=0, column=1, padx=5)

# Listbox Section
listbox_visible = False
listbox_frame = tk.Frame(window, bg="white", padx=10, pady=10)

listbox = tk.Listbox(listbox_frame, width=55, height=10)
listbox.pack(side="left")

scrollbar = tk.Scrollbar(listbox_frame)
scrollbar.pack(side="right", fill="y")

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

# Delete Button
tk.Button(window, text="Delete Selected Expense",
          bg="#f44336", fg="white",
          width=25, command=delete_expense).pack(pady=10)

window.mainloop()
