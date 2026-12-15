number=[10, 20, 10, 30, 20, 40, 50]
unique=[]
for num in number:
    if num  not in unique:
        unique.append(num)
print(unique)

numbers = [10, 50, 30, 80, 60, 80]
largest=number[0]
for i in number:
    if i > largest:
        largest=i
print(largest)

set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
print(set1&set2)

set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}
print(set1|set2)

#find min and max
numbers = (45, 12, 78, 23, 90, 5)
largest=number[0]
smallest=number[0]
for i in numbers:
    if i  >largest:
        largest=i
    if i < smallest:
        smallest=i
print(largest)
print(smallest)     

#dictionary creation
students = {"Rahul": 75,"Amit": 45,"Sneha": 90,"Priya": 65,"Rohit": 55}
print("student name and marks-->")
for name,marks in students.items():
    print(name,":",marks)
topper=max(students,key=students.get)
print("highest scoring student")
print(topper,":",students[topper])
total=sum(students.values())
avg=total/len(students)
print("students average marks:",avg)
print("how scored more than 60")
for name,marks in students.items():
    if marks>60:
        print(name,":",marks)


text="programming"
frequency={}
for char in text:
     if char in frequency:
         frequency[char]+=1
     else:
         frequency[char]=1
print(frequency)    

class employee:
    def __init__(self,id,name,department,salary):
        self.id=id
        self.name=name
        self.department=department
        self.salary=salary

    def  display_datails(self):
        print("employee id-->",self.id)
        print("employee name-->",self.name)
        print("employee departmet-->",self.department)
        print("employee salary-->",self.salary)
emp=employee(101,'anuja','data analyst',50000)
emp.display_datails()        

#bank
class bank:
    def __init__(self,accout_number,name,balance):
        self.accoout_number=accout_number
        self.name=name
        self.balance=balance

    def deposite(self,amount):
        if amount>0:
           deposite_amount=self.balance+amount
           print("amount deposite succefully")

    def withdram(self,amount):
        if amount>self.balance:
            withdram_amt=self.balance-self.balance
            print("amount withdram successfully")

    def check_balance(self):
        print("account id -->", self.accoout_number)
        print("holder name->",self.name)

        print("total_balance-->",self.balance)
bank=bank(1033254345,'anuja',50000)
bank.deposite(20000)
bank.withdram(10000)
bank.check_balance()            
               
                   











