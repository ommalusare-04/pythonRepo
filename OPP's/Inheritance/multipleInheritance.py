class A:
    def show_A(self):
        print("This is class A")


class B:
    def show_B(self):
        print("This is class B")


class C(A, B):
    def show_C(self):
        print("This is class C")


# Creating object
c = C()

# Calling methods of both parent classes
c.show_A()
c.show_B()

# Calling child class method
c.show_C()