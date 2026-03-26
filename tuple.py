#it is a collection of items
#they are ordered, unchangeable, and allow duplicate values.
my_courses=("html","css","bootstrap","python")
print (my_courses)
print(type(my_courses))
#Accessing th element /items
print(my_courses[0])
print(my_courses[3])
print(my_courses[2])
print( len(my_courses))
#loop
for course in my_courses:
    print(course)