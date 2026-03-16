class Student:
    def __init__(self, student_id, student_name, student_grade):
        self.student_id = student_id
        self.student_name = student_name
        self.student_grade = student_grade

    def get_student_info(self):
        print(f'Student ID: {self.student_id}\nStudent Name: {self.student_name}\nStudent Age: {self.student_grade}')

student = Student("2025-35623", "Marc", 2.2)
student.get_student_info()