import tkinter as tk
from tkinter import filedialog, messagebox
from logic.exporter import export_data

def create_menu(root, manager):
    menubar = tk.Menu(root)

    # File Menu
    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="Export", command=lambda: export_dialog(manager))
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.quit)
    menubar.add_cascade(label="File", menu=file_menu)

    # Edit Menu
    edit_menu = tk.Menu(menubar, tearoff=0)
    edit_menu.add_command(label="Clear All", command=lambda: clear_all(manager))
    menubar.add_cascade(label="Edit", menu=edit_menu)

    # Help Menu
    help_menu = tk.Menu(menubar, tearoff=0)
    help_menu.add_command(label="About", command=lambda: messagebox.showinfo("About", "Expense Tracker v1.0\nMade with Tkinter"))
    menubar.add_cascade(label="Help", menu=help_menu)

    root.config(menu=menubar)

def export_dialog(manager):
    file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt")])
    if file:
        export_data(manager, file)

def clear_all(manager):
    if tk.messagebox.askyesno("Confirm", "Clear all expenses?"):
        manager.clear_expenses()
