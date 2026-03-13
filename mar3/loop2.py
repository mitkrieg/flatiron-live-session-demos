student1 = 90
student2 = 100
student3 = 75
student4 = 79
total = 0


students = [student1, student2, student3, student4]
print(students)

def add_grade_to_total(total, newgrade):
    total = total + newgrade
    print('Total is', total)
    return total

for position in range(4):
    total = add_grade_to_total(total, students[position])

print('Average grade is', total/4)

total = 0

for student_grade in students:
    total = add_grade_to_total(total, student_grade)

print('Average grade is', total/4)
