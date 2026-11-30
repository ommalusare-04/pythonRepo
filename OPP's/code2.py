class Student:
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno

        self.__marks=marks

    college_name="ABC College"

    def student_details(self):
        print(f"Student name:{self.name}")
        print(f"Student Roll No::{self.name}")
        print(f"Colleng name:{Student.college_name}")
        print(f"MArks:{self.__marks}")

s1=Student("Om",16,78)
s1.student_details()
