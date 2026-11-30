# Grandparent class
class A:
    def show_A(self):
        print("This is class A")


# B inherits from A
class B(A):
    def show_B(self):
        print("This is class B")


# C inherits from B
class C(B):
    def show_C(self):
        print("This is class C")


# Creating object of class C
c = C()
c.show_A()
c.show_B()
c.show_C()