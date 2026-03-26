""""
while loop executes a block of code as long as a specified condition is true
syntax of while loop
while condition:
 #code to be executed
"""
x=1
while x<=5:
    print (" hello good morning")
    x+=1 #x=x+1
#print 10..20
y=10
while y<=20:
    print(y)
    if y==18:
        break
    y+=1
 #continue is used to skip the current iteration of the loop and move to the next  iteration 
z=3
while z<=10:
    if z==6:
        z+=1
        continue
    print(z)
    z+=1