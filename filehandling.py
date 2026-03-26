#open(filename,model)
#mode can be r(read),w(write),a(append)
#to write to a file , we need to open it in write mode
#if the file does not exist it wil be created
#if the file already exist, it will be created.
#if the file already exist it will be overwritten.
#to write to a file , we can use the write () method .
x=open ("deepseek.txt","w")
x.write("This is a pyrhon file")
x.close()
#to read from a file , we need to open it in read mode
#to read the contents of a file , use the read( method
y=open ("deepseek.txt","r")
print(y.read())
y.close()
#append-to add content in an existing file without overwriting it
#open it in append mode
z=open("deepseek.txt","a")
z.write("\n This is some appended text")
z.close()
#to read the contents of the file agin 
y=open("deepseek.txt","r")
print(y.read())
y.close()