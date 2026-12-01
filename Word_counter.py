text = input("Enter a sentence: ")

words = text.split()
characters = len(text.replace(" ", ""))
vowels = sum(1 for ch in text.lower() if ch in "aeiou")

print("Total Words:", len(words))
print("Total Characters:", characters)
print("Total Vowels:", vowels)
