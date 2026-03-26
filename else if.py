"""
if condition:
    block of code to be executed if condition is true
elif condition 2: 
block of code to be executed if condition is true
else:
    block of code to be executed if condition  are true
"""
a=5
if a>10:
    print(f"{a} is greater than 10")
elif a<5:
    print(f"{a} is less than 5")   
elif a==5:
    print(f"{a}is egual to 5")     
else:
    print(f"{a} is not greater than or less than 10")    
""""
a program that asks user to enter marks and prints the grade
80-100=A
70-79=B
60-69=C
50-59=D
<=Fail
"""
max=int(input("enter your max display grade:"))
if max>=80 and max<=100:
    print(f"{max} is grade A")
elif max>=70   and max<80:
    print(f"{max} is garde B")
elif max>=60   and max<70:
    print(f"{max} is garde C") 
elif max>=50   and max<60:
    print(f"{max} is garde D")  
else:
    print("fail")      
"""" 
a program that asks for age 
<18=minor
18-25 =young adult 
25-40=adult
40-65=mature adult
>65=elderly
""" 
age=int(input("enter your age:"))
if age >65 :
 print(f"{age} elderly")  
elif age>=40 and age<65 :
  print(f"{age}mature aldult") 
elif age>=25 and age<40 :
  print(f"{age} aldult")  
elif age>=18 and age<25 :
  print(f"{age} young aldult")  
else: 
   print("minor")       
    

