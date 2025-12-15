print("--- 1. Single Inheritance ---")

class Person:
    def __init__(self, name):
        self.name = name
    
    def display_name(self):
        return f"Name: {self.name}"

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)  
        self.student_id = student_id
    
    def student_info(self):
        return f"{self.display_name()}, Student ID: {self.student_id}"

student = Student("Lara", "S101")
print(student.student_info())
print("-" * 30)