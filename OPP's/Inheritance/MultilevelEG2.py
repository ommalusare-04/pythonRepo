class student:
    def accept(self):
        self.name=input("enter the student name:")

class marks(student):
    def marks(self):
        self.marks=float(input("enter the marks:"))

class result(marks):
    def calculate(self):
        if self.marks >= 40:
            self.status="Pass"
        else:
            self.status="Fail"
    def display(self):
        print(f"Name:{self.name}")
        print(f"Marks:{self.marks}")
        print(f"Status:{self.status}")


r=result()
r.accept()
r.marks()
r.calculate()
r.display()