#class is a blueprint for creating objects
#it defines a set of attributes and methods that the objects created from the class will have
class Students:
    #attribute-first_name, last_name, age
    #constructor
    #runs automatically when an object is created 
    def __init__ (self,first_name, last_name, age,course):
        self.first_name= first_name
        self.last_name=last_name
        self.age=age
        self.course=course
        #returns a readable string representation of the object
        def _str_(self):
            return f"The student name is {self.first_name} {self.last_name}, {self.age} years old, {self.course}"
        def _get_email(self):
            return f"{self.first_name}@emobilis.co.ke"
        #creating an object
        #object is an intance of a class, its created  from a class
        #object name= classname(passedvalue)
        st1=Students("mark","john", 18)
        print(st1.first_name)
        print(st1.last_name)
        print(st1.age)
        #creating another object
        student2 =Students("jane","maria","james","mit",19)
        print(student2)
        print(student2.first_name,student2.last_name)
        #creating another object
        student3=Students("michael","smith",20, "datascience")
        print(student3)
        print(student3.first_name,student3.last_name, student3.age , student3.course )