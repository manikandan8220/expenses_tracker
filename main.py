import tkinter as tk
from ui.menu_bar import create_menu
from ui.toolbar import create_toolbar
from ui.layout import create_layout
from logic.expense_manager import ExpenseManager

class ExpenseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("800x500")

        # Expense Manager Logic
        self.manager = ExpenseManager()

        # Menu
        create_menu(self.root, self.manager)

        # Toolbar
        create_toolbar(self.root, self.manager)

        # Layout (Frames + PanedWindow)
        create_layout(self.root, self.manager)

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseApp(root)
    root.mainloop()
