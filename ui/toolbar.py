import tkinter as tk
from ui.dialogs import add_category_dialog

def create_toolbar(root, manager):
    toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)

    add_btn = tk.Button(toolbar, text="Add Expense", command=manager.add_expense)
    add_btn.pack(side=tk.LEFT, padx=2, pady=2)

    del_btn = tk.Button(toolbar, text="Delete Expense", command=manager.delete_selected)
    del_btn.pack(side=tk.LEFT, padx=2, pady=2)

    cat_btn = tk.Button(toolbar, text="Add Category", command=lambda: add_category_dialog(manager))
    cat_btn.pack(side=tk.LEFT, padx=2, pady=2)

    toolbar.pack(side=tk.TOP, fill=tk.X)
