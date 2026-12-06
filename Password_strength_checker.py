password = input("Enter password: ")

if len(password) < 6:
    print("Weak Password")
elif password.isalnum():
    print("Medium Password")
elif any(char.isdigit() for char in password):
    print("Strong Password")
else:
    print("Medium Password")
