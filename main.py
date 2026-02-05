import tkinter as tk

# Create main window
window = tk.Tk()
window.title("Simple Expense Tracker")
window.geometry("400x400")

expenses = []

# Add expense
def add_expense():
    date = date_entry.get()
    desc = desc_entry.get()
    amount = amount_entry.get()

    if date != "" and desc != "" and amount != "":
        expense = date + " | " + desc + " | Rs " + amount
        expenses.append(float(amount))
        listbox.insert(tk.END, expense)
        total_label.config(text="Total: Rs " + str(sum(expenses)))

        date_entry.delete(0, tk.END)
        desc_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

# Labels and Entries
tk.Label(window, text="Date").pack()
date_entry = tk.Entry(window)
date_entry.pack()

tk.Label(window, text="Description").pack()
desc_entry = tk.Entry(window)
desc_entry.pack()

tk.Label(window, text="Amount").pack()
amount_entry = tk.Entry(window)
amount_entry.pack()

# Button
tk.Button(window, text="Add Expense", command=add_expense).pack(pady=10)

# Listbox to show expenses
listbox = tk.Listbox(window, width=45)
listbox.pack()

# Total Label
total_label = tk.Label(window, text="Total: Rs 0")
total_label.pack(pady=10)

window.mainloop()
