#list- are used to store multiple items in a single variable.
#list are ordered, changeable, and allow duplicate values.
students=["john","mary" ,"anrew" "mark","peter"]
print(students)
print(type(students))
#assecing list item
print(students[0])
print(students[2])
print(students [-1])
#changing list item 
students[0]="evans"
students[2]="timoteo"
print(students)
#list methods() sort(), append(), insert(),remove()
#append -adds an item to the end 
students.append("kate")
print(students)
#insert-adds an item at a given index
students.insert (3,"lucy")
print(students)
#remove-remove an item
students.remove("peter")
print(students)
#sort-sorts alphabetically
students.sort()
print (students)
#len-returns the length
print(len(students))
#loop
for x in students:
    print(x)
#A list for integers
mynums=[10,19,11,15,89,4]
print(mynums)
for y in mynums:
    print(y)    
