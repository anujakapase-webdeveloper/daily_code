
#table
n=5
for i in range(1,11):
     print(n*i)

#fact
n=6
fact=1
for i in range(1,n+1):
     fact=fact*i
     print(fact) 

#prime
n=4
count=0
for i in range(1,n+1):
     if n%i==0:
          count+=1
if count==2:
     print("prime")
else:
     print("not a prime")

#even 
n=2
if n%2==0:
     print("even")  

#odd
n=5
if n%2!=0:
     print("odd")

#reverse
n=12345
rev=0
for i in range(len(str(n))):
     digit=n%10
     rev=rev*10+digit
     n=n//10
print("reverse:",rev)   

#sum
n=1234
total=0
for i in range(len(str(n))):
     digit=n%10
     total=total+digit
     n=n//10
print("total",total)   

#count
n=12345
count=0
for i in str(n):
     count+=1
print(count)   

#fibonacci
a = 0
b = 1

for i in range(10):
    print(a)
    a, b = b, a + b


#   table
n=10
for i in range(1,11):
     print(n*i) 

#fact
n=5
fact=1
for i in range(1,n+1):
     fact=fact*i
print(f"factorial of {n}is {fact}")     

#even or add
n=5
if n%2==0:
     print("even")
else:
     print("odd")

#  prime
n=5
count=0
for i in range(1,n+1):
     if n%i==0:
          count+=1
if count==2:
     print("prime")
else:
     print("not a prime")   
     #prime
n=6
coun=0
for i in range(1,n+1):
     if n%i==0:
          count+=1
if count==2: 
 print("prime")
else:
     print("not a prime")  

#rev
num=12345
rev=0
for i in range(len(str(num))):
     digit=num%10
     rev=rev*10+digit
     num=num//10
print(rev)          

sum=12335
total=0
for i in range(len(str(sum))):
     digit=sum%10
     total=total+digit
     sum=sum//10
print(total) 

#fibonacci
a=0
b=1
for i in range(10):
     print(a)
     a,b=b,a+b

#palindrome
num=121
if str(num)==str(num)[::-1]:
     print("palindrome")
else:
     print("not a palindrome")  

     #sum of even numbers
total_sum=0
for i in range(0,51,2):
     sum=sum+i
print("sum of even number",sum)    




n=5
fact=1
for i in range(1,n+1):
     fact=fact*i
print(f"fact of {n}is{fact}")  

n=6
count=0
for i in range(1,n+1):
     if n%2==0:
          count+=1
if count==2:
     print("prime")
else:
     print("not a prime")

n=12345
total=0
for i in range(len(str(n))):
     digit=n%10
     total=total+digit
     num=n//10
print(f"sum of {n} is {total}")  

#rev
n=12345
rev=0
for i in range(len(str(n))):
     digit=n%10
     rev=rev*10+digit
     n=n//10
print(rev)  

#palindrome
n=141
if str(n)==str(n)[::-1]:
     print("palindrome")
else:
     print("is a palindrome")   

#sum of even number
sum=0
for i in range(0,51,2):
     sum+=i
print(sum)


#operator overlaoding
class calculation:
    def __init__(self,marks):
        self.marks=marks
    def __add__(self, other):
        return self.marks+other.marks
cal=calculation(20)
cal2=calculation(30)
print(cal+cal2)

#method overloading
class  calculation():
    def add(*args):
        total=0
        for i in args:
            total+=i
        print(total)
c=calculation 
c.add(10,20,30)
c.add(20,30)  


#method overriding
class animal:
    def sound(self):
        print("animal make sound")
class dog(animal):
    def sound(self):
        super().sound()
        print("barking")
d1=dog()
d1.sound()  

#abstraction
from abc import ABC,abstractmethod 
class vehicle(ABC):
     @abstractmethod
     def start_engine(self):
          pass
class  car(vehicle):
     def start_engine(self):
          return "car engine started"
c=car()
print(c.start_engine())    

#encapsulation
class bank():
     def bank_details(self,name,balance):
          self.name=name
          self.__balance=balance

     def display(self):
          print(f"name {self.name}")
          print(f"bank balance {self.__balance}")
     def get_balance(self):
          return self.__balance
     def set_balance(self,amount):
          if amount>0:
               self.__balance+=amount
          else:
               print("invalid amount")
     def display(self):
          print("accounter name-->",self.name)
          print(f"bank balance {self.__balance}")                
b=bank()
b.bank_details("anuja",5000)
print(b.get_balance())   
b.set_balance(1000)
print("total balance-->",b.get_balance())            


#even 
n=10
if n%2==0:
     print("even number")
else:
     print("odd number")     


#sum
n=1234
sum=0
for i in range(len(str(n))):
     digit=n%10
     sum=sum+digit
     n=n//10
print(sum)

#rev
n=23
rev=0
for i in range(len(str(n))):
     digit=n%10
     rev=rev*10+digit
     n=n//10
print(rev)   

#prime
n=10
count=0
for i in range(n,n+1):
     if n%i==0:
          count+=1
if count==2:          
     print("prime")
else:
     print("not a prime number")

n=121
if str(n)==str(n)[::-1]:
     print("policdrome")

a=0
b=1
for i in range(10):
     print(a)
     a,b=b,a+b


#encapsulation
class bank():
     def details(self,name,balance):
          self.name=name
          self.__balance=balance
     
     def get_blance(self):
          return self.__balance
     def set_balance(self,amount):
          if amount>0:
               self.__balance+=amount
          else:
               print("invalid amount")
     def display(self):
               print("name-->",self.name) 
               print("balance-->",self.__balance)          
bank=bank()
bank.details("anuja",500000)
print(bank.get_blance())
bank.set_balance(5000)
print("total balance",bank.get_blance())

#inheritance
class parent:
     def color(self):
          print("father color is black")
class child(parent):
     def height(self):
          print("child's height is 5 fits") 
c=child()
c.color()
c.height() 

#polymorphism
#method overriding
class Animal():
     def sound(self):
          print("animal make sound")
class cat(Animal):
     def sound(self):
          super().sound()
          print("meow meow")
c=cat()
c.sound()    

#rev
s="python"
rev=""
for i in s:
     rev=i+rev
print(rev)

s=12345
rev=0 
for i in range(len(str(s))):
     digit=s%10
     rev=rev*10+digit
     s=s//10
print(rev)


s='madam'
if s==s[::-1]:
     print("palindrome")

s=121
if str(s)==str(s)[::-1]:
     print("palindrom")


#prime
n=12
count=0
if i in range(n,n+1):
     count+=1
if count==2:
     print("prime")
else:
     print("not a prime")           

#fibonacci
a=0
b=1
for i in range(7):
     print(a)
     a,b=b,a+b


#largest number
a=24
b=14
c=30
if a>b and a>c:
     print(a)
elif b>c:
     print(b)
else:
     print(c)

#rev number
n=54321
rev=0
for i in range(len(str(n))):
     digit=n%10
     rev=rev*10+digit
     n=n//10
print(rev)   

name="anuja"
rev=""
for i in name:
     rev=i+rev
print(rev)     


#count vowels
s="python programming"
count=0
for i in s:
     if i in "aeoui":
          count+=1
print(count)          
               
#prime
num=4
count=0
for i in range(1,n+1):
     if i%2==0:
          count+=1
if count==2:
     print("prime")
else:
     print("not a prime number")

#largest number
a=10
b=29
c=54
if a>b and a>c:
     print("a is largest")     
elif b>c:
     print("b is largest")
else:
     print("c is largest")     


#palindrome
num=123325
if str(num)==str(num)[::-1]:
     print("palindrome")
else:
     print("not a palindrome")

num=1232321  
temp=num
rev=0
while temp>0:
     digit=temp%10
     rev=rev*10+digit
     temp=temp//10
if num==rev:
     print("palindrome")
else:
     print("not a palindrome")

#fibonacci
a=0
b=1
for i in range(8):
     print(a)
     a,b=b,a+b    


#largest number
list=[32,54,23,65,54]
largest=list[0]
for i in list:
     if i > largest:
      largest=i    
print(largest)      
