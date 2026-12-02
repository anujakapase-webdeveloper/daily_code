#excption handling
#ZeroDivisionError
try:
    result=10/0
except  ZeroDivisionError:
    print("cannot divisible  by zero")

#value error
try:
    number=int("hello")
except ValueError:
    print("store only integer value") 

#type error
try:
  total="age"+25  
except TypeError:
    print("cannot concatinate integer")

#index error
name="anuja"
try:
 print(name[6])  
except IndexError:
   print("out of range")


#key error
info={"name":"anuja"}
try:
 print(info["age"]) 
except KeyError:
   print("key not exist")                    

#name erroe
try:
 print(student)   
except NameError:
   print("this variable not found")

#filenotfounderror
try:
 file = open("meri_file.txt", "r")
except FileNotFoundError:
print(file)