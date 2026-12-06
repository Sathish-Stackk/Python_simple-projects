inventory = {"Pen": 10, "Book": 5, "Bag": 3}

item = input("Enter item name: ").title()
quantity = int(input("Enter quantity: "))

if item in inventory and inventory[item] >= quantity:
    inventory[item] -= quantity
    print("Stock updated:", inventory)
else:
    print("Item unavailable or insufficient stock")
