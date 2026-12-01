import random

while True:
    choice = input("Roll the dice? (yes/no): ")

    if choice.lower() == "yes":
        dice = random.randint(1, 6)
        print("You rolled:", dice)
    elif choice.lower() == "no":
        print("Game ended!")
        break
    else:
        print("Invalid choice!")
