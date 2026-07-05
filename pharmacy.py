def validate_name(name):
    if name == "":
        return False
    for ch in name:
        if ch >= "a" and ch <= "z":
            pass
        elif ch >= "A" and ch <= "Z":
            pass
        elif ch >= "0" and ch <= "9":
            pass
        elif ch == " " or ch == "-" or ch == "_":
            pass
        else:
            return False
    return True

def validate_price(price):
    for ch in price:
        if ch < "0" or ch > "9":
            return -1
    value = int(price)
    if value > 0:
        return value
    return -1

def validate_quantity(qty):
    for ch in qty:
        if ch < "0" or ch > "9":
            return -1
    value = int(qty)
    if value >= 0:
        return value
    return -1

def add_medicine(medicines, name, price, qty):
    if name in medicines:
        medicines[name]["qty"] += qty
    else:
        medicines[name] = {"price": price, "qty": qty}

def save_to_file(medicines, filename):
    file = open(filename, "w")
    for name in medicines:
        line = name + " " + str(medicines[name]["price"]) + " " + str(medicines[name]["qty"]) + "\n"
        file.write(line)
    file.close()

def check_exists(medicines, name):
    if name in medicines:
        return True
    return False

def check_stock(medicines, name, qty):
    if medicines[name]["qty"] >= qty:
        return True
    return False

def calculate_total(price, qty):
    return price * qty

def update_quantity(medicines, name, qty_sold):
    medicines[name]["qty"] -= qty_sold

def sell_medicine(medicines, name, qty):
    if not check_exists(medicines, name):
        return -1
    if not check_stock(medicines, name, qty):
        return -1
    total = calculate_total(medicines[name]["price"], qty)
    update_quantity(medicines, name, qty)
    return total

def show_all(medicines):
    for name in medicines:
        print(name, medicines[name]["price"], medicines[name]["qty"])

def search_medicine(medicines, name):
    if name in medicines:
        return medicines[name]
    return None

def format_record(name, data):
    return name + " " + str(data["price"]) + " " + str(data["qty"])

def load_from_file(filename):
    meds = {}
    file = open(filename, "r")
    for line in file:
        name, price, qty = line.split()
        meds[name] = {"price": int(price), "qty": int(qty)}
    file.close()
    return meds

def count_items(medicines):
    return len(medicines)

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

while True:
    print("1 Add Medicine")
    print("2 Sell Medicine")
    print("3 Show Inventory")
    print("4 Save File")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        if validate_name(name):
            price = validate_price(input("Price: "))
            if price != -1:
                qty = validate_quantity(input("Quantity: "))
                if qty != -1:
                    add_medicine(medicines, name, price, qty)
                    print("Added")
                else:
                    print("Invalid quantity")
            else:
                print("Invalid price")
        else:
            print("Invalid name")

    elif choice == "2":
        name = input("Name: ")
        qty = int(input("Quantity: "))
        result = sell_medicine(medicines, name, qty)
        if result == -1:
            print("Cannot sell")
        else:
            print("Total price:", result)

    elif choice == "3":
        show_all(medicines)

    elif choice == "4":
        filename = input("File name: ")
        save_to_file(medicines, filename)
        print("Saved")

    elif choice == "5":
        break

    else:
        print("Wrong choice")


