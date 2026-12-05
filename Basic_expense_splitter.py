total = float(input("Enter total bill: "))
people = int(input("Enter number of people: "))

if people > 0:
    share = total / people
    print("Each person pays:", round(share, 2))
else:
    print("Invalid number of people")
