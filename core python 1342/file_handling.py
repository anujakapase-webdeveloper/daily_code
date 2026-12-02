#file handling
#how to create file

'''file=open("studentdata.txt","x")
print("file cerated successfully")
file.close()'''

#how to write data in a file
file=open("studentdata.txt","w")
file.write("student ID:01\n")
file.write("student name:Anuja\n")
file.write("student course:data analyst\n")
file.write("course fees:23000\n")
print("data inserted\n")
file.close()

#how to read data from a file
file=open("studentdata.txt","r")
data=file.read()
print(data)
file.close()

#how to append data to a file
file=open("studentdata.txt","a")
file.write("city:pune")
file.close()

file=open("studentdata.txt","r")
data=file.read()
print(data)
file.close()

#how to remove data from a file
with open("studentdata.txt","w") as file:
    pass
print("all data removed")

file=open("studentdata.txt","r")
data=file.read()
print(data)
file.close()

import os 
os.remove("studentdata.txt")
print("file deleted successefully")







#with statement
file= open("employee.txt","x")


with open("employee.txt","w")as file:
    file.write("hello world\n")
    print("data inserted")

with open("employee.txt","r")as file:
    data=file.read()
    print(data)

with open("employee.txt","a")as file:
    file.write("hii anuja")
    print("data append")   

import os
os.remove("employee.txt")
print("file deleted")     















































































































'''#file writing
with open("student1.txt","w") as file:
    file.write("student Id-->5\n")
    file.write("student name-->Anuja\n")
    file.write("student course-->python\n")
    file.write("student fees-->23000")
    print("data ")

#file reading
with open("student1.txt","r") as file:    
    data=file.read()
    print(data)

#readline
with open("student1.txt","r") as file:    
  data=file.readline()
  print(data)

#readlines
with open("student1.txt","r") as file:    
 data=file.readlines()
 print(data)
'''

   
