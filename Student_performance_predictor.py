
def analyze_student(name, marks):
    average = sum(marks) / len(marks)

    highest = max(marks)
    lowest = min(marks)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("\n--- Student Report ---")
    print("Name:", name)
    print("Average:", round(average, 2))
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Grade:", grade)

    if average < 40:
        print("Recommendation: Needs improvement.")
    elif average < 75:
        print("Recommendation: Keep practicing.")
    else:
        print("Recommendation: Excellent performance!")

name = input("Student name: ")

marks = []

for i in range(5):
    mark = float(input(f"Enter subject {i + 1} marks: "))

    if not 0 <= mark <= 100:
        print("Marks must be between 0 and 100.")
        break

    marks.append(mark)
else:
    analyze_student(name, marks)
  
