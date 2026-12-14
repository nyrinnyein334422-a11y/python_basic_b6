from student import get_student_info
from grade import calculate_grade

name, student_id = get_student_info() #tuple one or more values
# name, student_id ="NN",20

marks = float(input("Enter student marks: "))
grade = calculate_grade(marks)

print("\n ----- Student Report -----")
print("Student Name:", name)
print("Student ID:", student_id)
print("Student Marks:", marks)
print("Grade:", grade)
