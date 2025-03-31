from faker import Faker
import random
import time
fake = Faker('az.Az')
class Student:
    def __init__(self, name, surname, age, weight):
        self.name = name
        self.surname = surname
        self.age = age
        self.weight = weight
        self.student_grade = random.randint(0, 100)
        self.student = []

    def check_student_grade(self):
        if 90<=self.student_grade<=100:
            print(f"Student grade is: {self.student_grade}")
            time.sleep(3)
            print("A+")
        elif 80<=self.student_grade<=89:
            print(f"Originally grade is: {self.student_grade}")
            time.sleep(3)
            print("B")
        elif 70<=self.student_grade<=79:
            print(f"{self.student_grade}")
            time.sleep(3)
            print("C")
        elif 60<=self.student_grade<=69:
            print(f"{self.student_grade}")
            time.sleep(3)
            print("D")
        elif 50<=self.student_grade<=59:
            print(f"{self.student_grade}")
            time.sleep(3)
            print("E")
        elif 40<=self.student_grade<=49:
            print(f"{self.student_grade}")
            time.sleep(3)
            print("F")
        elif 30<=self.student_grade<=39:
            print(self.student_grade)
            time.sleep(3)
            print("G")
        elif 20<=self.student_grade<=29:
            print(self.student_grade)
            time.sleep(3)
            print("H")
        elif 10<=self.student_grade<=19:
            print({self.student_grade})
            time.sleep(3)
            print("M")
        else:
            print(self.student_grade)
            time.sleep(3)
            print("K")

    def show_student_grade(self):
        return f"Student grade is: {self.student_grade}"
    
    def add_student(self):
     num = int(input("Please enter your num:"))
     for x in range(num):
       result = fake.name()
       self.student.append(result)
     return self.student
    print()
        
student = Student("Mustafa", "Eliyev", 12, 44.5)
print(student.name)
print(student.surname)
print(student.age)
print(student.weight)
student.check_student_grade()
print(student.show_student_grade())
print(student.add_student())