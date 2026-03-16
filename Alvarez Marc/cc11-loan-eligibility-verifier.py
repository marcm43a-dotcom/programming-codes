student_grades = int(input("Enter student grades: "))
student_age = int(input("Enter student age: "))

if student_grades >= 85 and student_age >= 21:
    print("You are eligible for the loan")
else:
    print("Sorry, you are not yet eligible to avail for the loan")