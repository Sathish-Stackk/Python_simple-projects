balance = 5000

while True:
    print("\n1. Check Balance  2. Deposit  3. Withdraw  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        print("Balance:", balance)
    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount")
    elif choice == "3":
        amount = float(input("Withdraw amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount")
    elif choice == "4":
        break
    else:
        print("Invalid choice")
