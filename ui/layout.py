import tkinter as tk
from tkinter import ttk

def create_layout(root, manager):
    # Top Frame - Entry Form
    top_frame = tk.Frame(root, pady=10)
    top_frame.pack(side=tk.TOP, fill=tk.X)

    tk.Label(top_frame, text="Description").pack(side=tk.LEFT, padx=5)
    desc_entry = tk.Entry(top_frame)
    desc_entry.pack(side=tk.LEFT, padx=5)

    tk.Label(top_frame, text="Amount").pack(side=tk.LEFT, padx=5)
    amt_entry = tk.Entry(top_frame)
    amt_entry.pack(side=tk.LEFT, padx=5)

    cat_var = tk.StringVar()
    cat_menu = ttk.Combobox(top_frame, textvariable=cat_var, values=manager.categories)
    cat_menu.pack(side=tk.LEFT, padx=5)

    tk.Button(top_frame, text="Add", command=lambda: manager.add_expense(desc_entry.get(), amt_entry.get(), cat_var.get())).pack(side=tk.LEFT, padx=5)

    # PanedWindow - Categories Left | Transactions Right
    paned = tk.PanedWindow(root, orient=tk.HORIZONTAL)
    paned.pack(fill=tk.BOTH, expand=1)

    # Left - Categories
    left_frame = tk.Frame(paned, bg="lightgrey")
    tk.Label(left_frame, text="Categories", bg="lightgrey").pack()
    manager.cat_listbox = tk.Listbox(left_frame)
    manager.cat_listbox.pack(fill=tk.BOTH, expand=True)
    paned.add(left_frame)

    # Right - Transactions
    right_frame = tk.Frame(paned)
    tk.Label(right_frame, text="Transactions").pack()
    manager.trans_listbox = tk.Listbox(right_frame)
    manager.trans_listbox.pack(fill=tk.BOTH, expand=True)
    paned.add(right_frame)

    # Bottom Summary
    bottom_frame = tk.Frame(root, pady=5)
    bottom_frame.pack(side=tk.BOTTOM, fill=tk.X)
    manager.summary_label = tk.Label(bottom_frame, text="Total: 0")
    manager.summary_label.pack()
