hours = float(input("Enter parking hours: "))

if hours <= 1:
    fee = 20
else:
    fee = 20 + (hours - 1) * 10

print("Parking fee: ₹", round(fee, 2))
