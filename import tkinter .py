import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog

medicines = {
    "Ex forage": {"price": 218, "qty": 20},
    "Osteocare": {"price": 150, "qty": 20},
    "Omega-3 plus": {"price": 175, "qty": 20},
    "Hibiotic": {"price": 173, "qty": 20},
    "Augmentin": {"price": 210, "qty": 20},
    "Bialcofan": {"price": 48, "qty": 20},
    "Plavix": {"price": 280, "qty": 20},
    "Crestolip": {"price": 600, "qty": 20}
}

def validate_name(name):
    if name == "":
        return False
    for ch in name:
        if ch.isalnum() or ch in " -_":
            continue
        else:
            return False
    return True

def validate_number(value):
    return int(value) if value.isdigit() else -1

def add_medicine_gui():
    name = simpledialog.askstring("Add Medicine", "Enter medicine name:")
    if not validate_name(name):
        messagebox.showerror("Error", "Invalid name")
        return
    price = simpledialog.askstring("Add Medicine", "Enter price:")
    price = validate_number(price)
    if price == -1 or price <= 0:
        messagebox.showerror("Error", "Invalid price")
        return
    qty = simpledialog.askstring("Add Medicine", "Enter quantity:")
    qty = validate_number(qty)
    if qty == -1 or qty < 0:
        messagebox.showerror("Error", "Invalid quantity")
        return
    if name in medicines:
        medicines[name]["qty"] += qty
    else:
        medicines[name] = {"price": price, "qty": qty}
    messagebox.showinfo("Success", f"{name} added/updated successfully!")

def sell_medicine_gui():
    name = simpledialog.askstring("Sell Medicine", "Enter medicine name:")
    if name not in medicines:
        messagebox.showerror("Error", "Medicine not found")
        return
    qty = simpledialog.askstring("Sell Medicine", "Enter quantity:")
    qty = validate_number(qty)
    if qty == -1 or qty <= 0:
        messagebox.showerror("Error", "Invalid quantity")
        return
    if medicines[name]["qty"] < qty:
        messagebox.showerror("Error", "Not enough stock")
        return
    total = medicines[name]["price"] * qty
    medicines[name]["qty"] -= qty
    messagebox.showinfo("Sold", f"Total price: {total}")

def show_inventory_gui():
    inventory = ""
    for name, data in medicines.items():
        inventory += f"{name} - Price: {data['price']} - Qty: {data['qty']}\n"
    messagebox.showinfo("Inventory", inventory if inventory else "No medicines available.")

def save_file_gui():
    filename = filedialog.asksaveasfilename(defaultextension=".txt")
    if filename:
        with open(filename, "w") as f:
            for name, data in medicines.items():
                f.write(f"{name} {data['price']} {data['qty']}\n")
        messagebox.showinfo("Saved", "File saved successfully!")

root = tk.Tk()
root.title("Medicine Inventory System")
root.geometry("400x300")

tk.Button(root, text="Add Medicine", width=20, command=add_medicine_gui).pack(pady=10)
tk.Button(root, text="Sell Medicine", width=20, command=sell_medicine_gui).pack(pady=10)
tk.Button(root, text="Show Inventory", width=20, command=show_inventory_gui).pack(pady=10)
tk.Button(root, text="Save File", width=20, command=save_file_gui).pack(pady=10)
tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=10)

root.mainloop()
