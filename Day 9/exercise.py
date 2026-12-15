# Grading Program (exercise)
# Turn each student's score into a grade.
#   91 - 100 : Outstanding
#   81 - 90  : Exceeds Expectations
#   71 - 80  : Acceptable
#   70 or lower : Fail

student_scores = {
    "Harry": 88,
    "Ron": 78,
    "Hermione": 95,
    "Draco": 75,
    "Neville": 60,
}

student_grades = {}   # empty dictionary to fill with the results

for student in student_scores:
    score = student_scores[student]
    if score > 90:
        student_grades[student] = "Outstanding"
    elif score > 80:
        student_grades[student] = "Exceeds Expectations"
    elif score > 70:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"

print(student_grades)