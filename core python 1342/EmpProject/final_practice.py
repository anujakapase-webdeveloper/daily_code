#set methods
#add
set={'anuja','gayatri','shubhangi'}
set.add('cherry')
print(set)

#remove
set.remove('cherry')
print(set)

#set operations
#union
set1={1,2,3,4,5}
set2= {3,4,5,6,7,8}
print(set1|set2)

#intersection
print(set1&set2)

#defference
print(set1-set2)

#symmetric defference
print(set1^set2)

#frozen set
fruits=frozenset(['apple','banana','cherry'])
print(fruits)
print(type(fruits))

# functions
def add():
    a=10
    b=20
    print(a+b)
add()  

#built-in functions
#print()
print("hello data analyst")
#len()
name='anuja'
print(len(name))
#type()
print(type(name))
#id()
print(id(name))
#min()
num=[23,65,73,56,22]
print(min(num))
#max()
print(max(num))
#sum()
print(sum(num))

#user defined functions
#with args and with return
def add(a,b):
    return a+b
add(2,4)

#no args no return
def add():
    a=30
    b=48
    print(a+b)
add()

#with args no return
def add(a,b):
    print(a+b)
add(34,76)

#no args with return 
def add():
    a=23
    b=76
    return a+b
add()

#args in python
def students(*args):
    print(args)
students(23,65,34,78)  

def add(*args):
    total=0
    for i in args:
        total+=i
    print('addition:',total) 
add(1,2,3,4,7,67)  

#**kwargs
def students(**kwargs):
    print(kwargs)
students(name='anuja',city='pune')

#local variables
def student():
    name='aniket'
    print(name)
student()

#global variable
name='jay'
def student():
    age=5
    print(age)
print(name)
student()    

#global keyword
def customer():
    global cut
    cut='chotu'
customer()
print(cut)

#nested function
def outer():
    print("this is a out function")
    def inner():
        print('this is inner function')
    inner()
outer()  

#object-oriented programming
#class& object
class student():
    name='aniket'
    age=18
    def display(self):
      print('students name:',self.name)
      print('student age:',self.age)
std=student()    
std.display()   

#constructor
class student():
    def __init__(self):
        print("welcome to the python class")
s1=student()   

#parameterized constructor
class student():
    def __init__(self,name,city):
        self.name=name
        self.city=city
    def display(self):
        print('student name:',self.name)   
        print('student city:',self.city)
s=student('aniket','pune')
s.display() 

#non parameterized constructor
class student():
    def __init__(self):
        self.name='anuja'
        self.city='pune'
    def display(self):
        print('student name:',self.name)
        print('student age:',self.city)
s=student()
s.display()

#encapsulation
#public
class student():
    name='rahul'
s=student()
print(s.name)  

#protected
class student():
    _name='anuja'
s=student()
print(s._name)  

#private
class bank():
    __name='aniket'
    def get(self):
        return self.__name
s=bank()
s.get()
print(s.get)  

#name mangling
class student():
    def __init__(self):
       self.__name='jay'
s=student()
print(s._student__name)        

#continue
for i in range(1,6):
    if i==3:
        continue
    print(i)

#break
for i in range(1,10):
    if i==4:
        break
    print(i)    

#inheritance
# single inheritance
class animal():
    def sound(self):
        print("animal make sound")
class cat(animal):
    def sound(self):
        super().sound()
        print("meow meow") 
c=cat()
c.sound()   

#multiple inheritance
class father():
    def riding(self):
        print("riding  car")
class mother():
    def cooking(self):
        print("cooking receipi")
class child(father,mother) :
    def sport(self):
        print("running,high jump")                
c=child()
c.riding()
c.cooking()
c.sport()

#multilevel inheritance
class grandfather():
    def home(self):
        print("grandfther's home")
class father(grandfather):
    def car(self):
        print("father's home")
class child(father):
    def cycle(self):
        print("my cycle")
c=child()
c.home()
c.car()
c.cycle() 

#heirarcical inheritance
class father():
    def home(self):
        print("father's home")
class child1(father):
    def sports(self):
        print("running")
class child2(father) :
    def study(self):
        print("engineering")

c1=child1()
c1.home()
c1.sports()
c2=child2()
c2.home()
c2.study()


#hybrid inheritance
class A():
    def show1(self):
        print("A")
class B(A):
    def show2(self):
        print("B")
class C(A):
    def show3(self):
        print("C") 
class D(B,C):
    def show4(self):
        print("D")
d=D()
d.show1()
d.show2()
d.show3()
d.show4()


#mothod overriding
class animal():
    def sound(self):
        print("make sound")
class cat(animal):
    def sound(self):   
        super().sound() 
        print("meow meow")
c=cat()
c.sound()        


#method overloading
class calculation():
    def addition(self,*args):
        total=0
        for i in args:
            total+=i
        print(total)
c=calculation()
c.addition(23,65,34,6,54)
c.addition(543,23,652,34465,24)

#duck typing
class dog():
    def sound(self):
              print("bow bow")
class cat():
    def sound(self):
              print("meow meow")
class cow():
    def sound(self):
        print("ambha")
def ani_snd(animal):
    animal.sound()
ani_snd(dog())
ani_snd(cat())
ani_snd(cow())  

#operator overloading
class student():
    def marks(self,marks):
        self.marks=marks
    def __add__(self, other):
        return self.marks+other.marks    
s1=student()
s1.marks(34)
s2=student()
s2.marks(54)
print(s1+s2)        


