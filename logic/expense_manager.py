import tkinter as tk

class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.categories = ["Food", "Travel", "Bills"]
        self.cat_listbox = None
        self.trans_listbox = None
        self.summary_label = None

    def add_expense(self, desc="No Desc", amt="0", category="General"):
        try:
            amt = float(amt)
            self.expenses.append((desc, amt, category))
            self.refresh()
        except ValueError:
            tk.messagebox.showerror("Error", "Amount must be a number")

    def delete_selected(self):
        if self.trans_listbox:
            sel = self.trans_listbox.curselection()
            if sel:
                self.expenses.pop(sel[0])
                self.refresh()

    def add_category(self, category):
        self.categories.append(category)
        if self.cat_listbox:
            self.cat_listbox.insert(tk.END, category)

    def clear_expenses(self):
        self.expenses.clear()
        self.refresh()

    def refresh(self):
        if self.trans_listbox:
            self.trans_listbox.delete(0, tk.END)
            for desc, amt, cat in self.expenses:
                self.trans_listbox.insert(tk.END, f"{desc} - ₹{amt:.2f} [{cat}]")
        if self.summary_label:
            total = sum(amt for _, amt, _ in self.expenses)
            self.summary_label.config(text=f"Total: ₹{total:.2f}")
