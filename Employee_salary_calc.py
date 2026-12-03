salary = float(input("Enter basic salary: "))

hra = salary * 0.20
da = salary * 0.10
bonus = salary * 0.05

total = salary + hra + da + bonus

print("Basic Salary:", salary)
print("HRA:", hra)
print("DA:", da)
print("Bonus:", bonus)
print("Total Salary:", total)
