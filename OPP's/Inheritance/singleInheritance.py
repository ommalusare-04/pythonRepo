# Parent class
class Parent:
    def method1(self):
        print("Parent class method")


# Child class
class Child(Parent):
    def method2(self):
        print("Child class method")


# Create child class object
obj = Child()

obj.method1()  # Parent class method
obj.method2()  # Child class method