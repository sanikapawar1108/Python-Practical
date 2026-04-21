# Define a class
class Student:
    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Create object (instance)
s1 = Student("Sanika", 20)

# Call method using object
s1.display()
