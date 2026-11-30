subjects = ["Math", "Python", "English", "Science", "Computer"]
marks = []

for subject in subjects:
    score = float(input(f"Enter {subject} marks: "))
    marks.append(score)

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average:", round(average, 2))

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")
