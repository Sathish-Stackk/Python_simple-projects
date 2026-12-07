sentence = input("Enter a sentence: ").lower()
words = sentence.split()
duplicates = []

for word in words:
    if words.count(word) > 1 and word not in duplicates:
        duplicates.append(word)

print("Duplicate words:", duplicates)
