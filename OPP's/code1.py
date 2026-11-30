class MyClass:
    def __init__(self,name):
        self.name=name

    def print(self):
        return self.name

n=MyClass("om")
print("name is:",n.print())