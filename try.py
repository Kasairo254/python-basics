"""
try:
   block of code that can cause an error 
except:
   block of code that will be executed if an error occurs"""
try:
    num=(input("enter a number")) 
    print(10/num)
except:  
    print("you cannot divide a number by zero")
    #another example of try and execpt
try:
    print(x)   
except NameError :
    print("x is not defined")
