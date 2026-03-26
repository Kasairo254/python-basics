#inheritance is a concep in object oriented programming (oop)
#that allows a class (called a child or subclass ) to nherit
#attributes and methods from another class (called a parent or superclass)
#this promotes codes reusability
#superclass
class Person:
    def __init__(self,first_name,last_name,age):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age
    def __str__(self):
        return f"The person is{self.first_name} {self.last_name}, Age: {self.age} years old"
    #function that returns fullname
    def get_fullname (self):
        return f"The person is {self.first_name}{self.last_name}"
    def welcome (self):
        return f"welcome ({self.first_name} to the world)"
#create an object of the person class
person1= Person("John","Doe",30)
print(person1)
print(person1.get_fullname())
print(person1.welcome())
#subclass
class Student(Person):
    def __str__(self):
      return f"The student {self.first_name} {self.last_name}, Age: {self.age} years old"
    def welcome(self):
        return f"welcome {self.first_name} to emoilis"
 #creating an object of the student class
student1=Student("Evans" , "kasairo",18)  
print(student1) 
print(student1.welcome())
print(student1.get_fullname())
#calling the get_fullname from the person class
print(student1.get_fullname())