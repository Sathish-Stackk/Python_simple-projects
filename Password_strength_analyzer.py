
import re

def analyze_password(password):
    score = 0
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Contains uppercase": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase": bool(re.search(r"[a-z]", password)),
        "Contains numbers": bool(re.search(r"\d", password)),
        "Contains special characters": bool(re.search(r"[^a-zA-Z0-9]", password))
    }

    for description, passed in checks.items():
        print(f"{'✓' if passed else '✗'} {description}")
        score += passed

    levels = {
        0: "Very Weak",
        1: "Very Weak",
        2: "Weak",
        3: "Moderate",
        4: "Strong",
        5: "Very Strong"
    }

    print("\nPassword Strength:", levels[score])

password = input("Enter your password: ")
analyze_password(password)
