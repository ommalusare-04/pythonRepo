
# Using property decorator

class Student:

    def __init__(self):
        # Private data member
        # Initially marks are 0
        self.__marks = 0

    # GETTER METHOD
    # @property allows us to access this method like a variable.
    # It returns the value of private variable __marks.
    @property
    def marks(self):
        return self.__marks

    # SETTER METHOD
    # @marks.setter allows us to update marks like a variable.
    # The value assigned to s.marks is received in 'value'.
    @marks.setter
    def marks(self, value):

        # Validation: Marks must be between 0 and 100.
        if 0 <= value <= 100:
            self.__marks = value

        else:
            print("Invalid marks! Enter marks between 0 and 100.")


# Creating object
s = Student()

# Calling setter indirectly
# 80 is passed to the value parameter.
s.marks = 80

# Calling getter indirectly
# Returns the value of private variable __marks.
print(s.marks)
