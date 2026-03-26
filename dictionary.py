#stores key value pairs in a  single variable 
students={
    "name":"evans",
    "age": 18,
    "course":"html",
    "country":"kenya",
}
print(students)
print(type(students))
#assessing a value
print(students["name"])
print(students["age"])
print(students["course"])   
print(students["country"])
#updating a value
students["course"]="python"
print(students)
#adding a new key value pair
students["country"]="nairobi"
print(students)
#printung all keys
print(students.keys())
#printing all  value in  the dictionary
print(students.values())
#printing all key value pairs in the dictionary
print(students.item())

#loop through a dictionary keys
for x in students.keys():
    print (x)
#looping through a dictionary values
for y in students.values():
    print(y)
#looping through a dictionary key value pairs
for a,b in students.items():
    print(f"{a}:{b}")
