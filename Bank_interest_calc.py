principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))
time = float(input("Enter time in years: "))

interest = (principal * rate * time) / 100
total = principal + interest

print("Interest Amount:", interest)
print("Total Amount:", total)
