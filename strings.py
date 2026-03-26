#strings are sequence of characters that are used to store and present text-based data in
#creating a string
first_name="evans"
last_name="kasairo"
#concatenating string use "+"
full_name=first_name+" "+last_name
print(full_name)
#string formatting
age=30
print(f"my name is {first_name} and i am {age}years old.")
#string method upper(),-capital, lower(),title(),find(),replace()
message="hello world"
#capitalize upper()
print(message.upper())
#lowercase lower()
print(message.lower())
#capitalize the first letter of each word
print(message.title())
#returns the index of the first occurrence of the specified direction
print(message.find("e"))
#replace a  specified value with another value
print(message.replace("world","python"))
# a length of a string
course="python programming"
print(course[0:6])
#7 to end a string 
print(course[7:])
#every second character
print(course[::2])
#full
#stack
#fullsta
text="fullstack"
print(text[0:3])
#escape characters
#\n-moves the text to a new linetext="fullstack"
print("hello \n this is python")
#\t-adds a tab space
print("Name \t evans")
#\'-adds a single qoute
print("it\' is a nice day")
#adds a double qoute
print("she said \"hello\" to me")
#\\ adds a backslash
print("this is a backslash \\")
#"don't"  just play on your phone program it "-Barrack obamma "
#she said "i love python programming"
print("don\'t  just play on your phone program \"-Barrack obama  ")