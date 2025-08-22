import tkinter as tk
from tkinter import simpledialog, messagebox

def add_category_dialog(manager):
    category = simpledialog.askstring("New Category", "Enter category name:")
    if category:
        manager.add_category(category)
        messagebox.showinfo("Success", f"Category '{category}' added!")
