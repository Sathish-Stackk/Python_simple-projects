name = input("Enter your name: ").lower()
year = input("Enter birth year: ")

username = name.replace(" ", "_") + year[-2:]
print("Generated username:", username)
