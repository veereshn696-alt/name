marks = int(input("Enter the marks of the student: "))

if marks >= 85:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 55:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)