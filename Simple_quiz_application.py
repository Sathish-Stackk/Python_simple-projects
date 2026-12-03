questions = {
    "What is the capital of India? ": "delhi",
    "Which language is used for AI? ": "python",
    "How many days are in a week? ": "7"
}

score = 0

for question, answer in questions.items():
    user = input(question).lower()

    if user == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("Your Score:", score, "/", len(questions))
