class Stud:
    count=0
    def __init__(self,name):
        self.name=name
        Stud.count+=1
        print("student added")

    def __del__(self):
        Stud.count-=1
        print("Student data destroyed")

    @classmethod
    def total_student(cls):
        print("total students:",cls.count)

s1=Stud("om")
s2=Stud("raj")
s3=Stud("ravi")
s4=Stud("jon")
Stud.total_student()
del s2
Stud.total_student()

