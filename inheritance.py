#single inheritance
# Parent class
class Animal:
    def sound(self):
        print("Animal makes sound")

# Child class
class Dog(Animal):
    def bark(self):
        print("Dog barks")

# Create object
d = Dog()

d.sound()   # from parent class
d.bark()    # from child class

#multiple inheritance
# Parent class 1
class Father:
    def skill1(self):
        print("Driving")

# Parent class 2
class Mother:
    def skill2(self):
        print("Cooking")

# Child class
class Child(Father, Mother):
    def skill3(self):
        print("Playing")

# Create object
c = Child()

c.skill1()  # from Father
c.skill2()  # from Mother
c.skill3()  # from Child
