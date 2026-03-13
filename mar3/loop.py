student1 = 90
student2 = 100
student3 = 75
student4 = 79

counter = 0
total = 0

students = [student1, student2, student3, student4]
print(students)

while True:
    
    total = total + students[counter]
    print('current total', total)
    counter = counter + 1

    if counter == 4:
        break

print('The average grade is:', total/4)