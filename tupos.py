#it is a collection of items
#they can ordered but cannot be changed (imutable)but allows duplications
my_courses=("HTML","CSS","BOOTSRAP","PYTHON")
print(my_courses)
print(type(my_courses))
#Accessing the elements/items
print(my_courses[0])
print(my_courses[2])
print(my_courses[3])
print(len(my_courses))
#loop
for course in my_courses:
    print(course)