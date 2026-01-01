import random 

students = {
    "Alice": [random.randint(0, 100)],
    "Bob": [random.randint(0, 100)],
    "Charlie": [random.randint(0, 100)],
    "Diana": [random.randint(0, 100)]
}

failing_students = []

for student, grades in students.items():
    total_grades = sum(grades)
    length = len(grades)
    student_average = total_grades / length
    highest_score = max(grades)
    if student_average < 60:
        failing_students.append((student, student_average))

print(f"Student: {student} -> Grade: {grades}")
print(f"Student: {student} -> Student average: {student_average} -> Highest score: {highest_score}")
print(f"Failed student: {failing_students}")
