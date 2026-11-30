items = {}
total = 0

while True:
    name = input("Item name (done to finish): ")
    if name.lower() == "done":
        break

    price = float(input("Item price: "))
    if price <= 0:
        print("Enter a valid price")
        continue

    items[name] = price
    total += price

print("\n--- Shopping Bill ---")
for item, price in items.items():
    print(f"{item}: ₹{price:.2f}")

print("Total Bill: ₹", round(total, 2))
