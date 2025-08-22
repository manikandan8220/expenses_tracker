import csv

def export_data(manager, filepath):
    with open(filepath, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Description", "Amount", "Category"])
        writer.writerows(manager.expenses)
