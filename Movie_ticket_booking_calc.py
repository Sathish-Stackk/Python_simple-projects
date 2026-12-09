tickets = int(input("Enter number of tickets: "))
price = 150

total = tickets * price

if tickets >= 5:
    total *= 0.90

print("Tickets booked:", tickets)
print("Total amount: ₹", round(total, 2))
