#for loop is used to iterate over a sequence (list, tuple,strings)etc
#syntax of loop
#for variable in sequence:
    #code to be executed
#loop the list
fruits=["apple", "banana", "oranges","mangoes"]
for fruit in fruits:
    print(fruit)
 #loop through   a string 
message="hello"
for x in message:
    print(x)
    #loop through a range of numbers range (start,stop,step)
    for y in range(6):
        print(y)
    for z in range(10,15):
        print(z)
    for a in range(2,10,2):
        print(a)
#break statement  is used to terminate the loop when a certain condition is met
courses=["python", "html","css","bootsrap"]   
for course in courses:
    if courses=="css":
      break
    print(course)
   