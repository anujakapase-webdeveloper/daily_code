#reverse a list
numbers = [10, 20, 30, 40, 50]

numbers.reverse()

print(numbers)

#remove duplicates

numbers = [10, 20, 10, 30, 20, 40]

result = list(set(numbers))

print(result)

#remove duplicates

numbers = [10, 20, 10, 30, 20, 40]

result = list(dict.fromkeys(numbers))

print(result)

#find second largest number
list1=[224,53,87,56,93,53,87]
unique=list(set(list1))
unique.sort()
print("second largest number:",unique[-2])

#find even and odd numbers from a list
list1=[1,2,3,4,5,6,7,8,9]
even=0
odd=0
for i in list1:
    if i%2==0:
        even+=1
    if i%2==1:
        odd+=1
print("even:",even)
print("odd:",odd)    

#find positive and negative numbers
list1=[1,3,5,-45,-6,7,-8,4,-5]
positive=[]
nagative=[]
for i in list1:
    if i>0:
        positive.append(i)
    if i<0:
        nagative.append(i)
print("positive:",positive)
print("negative:",nagative)    

#prime 
num=2
count=0
for i in range(1,num+1):
    if num%i==0:
       count+=1
if count==2:
    print("prime") 
else:
    print("not a prime")     

#largest number
a=10
b=20
c=15
if a>b and a>c:
    print("a is largest ")
elif b>c:
    print("b is greater")  
else:
    print("c is greater")   

#palindrome
num=1221
temp=num
rev=0
while temp>0:
    digit=temp%10
    rev=rev*10+digit 
    temp=temp//10
if num==rev:
    print("palindrome")
else:
    print("not a polindrome")   

#fibonacci
a=0
b=1
for i in range(5):
    print(a)
    a,b=b,a+b   

#find largest number in a list
list=[12,54,36,74,24]
largest=list[0]
for i in list:
    if i>largest:
        largest=i
print(largest)   

#remove duplicate
list=[10,20,30,20,10,40,50]
lis=[]
for i in list:
    if i not in lis:
        lis.append(i)
print(lis)     

#separate even and odd
list=[1,2,3,4,5,6,7,8,9,0]
even=[]
odd=[]
for i in list:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even) 
print(odd)    

#find missing number
list=[1,2,3,5,6,7,8,9]
n=9
missing_number=(n*(n+1)//2)-sum(list)
print(missing_number)

#find missing two numbers
list=[1,2,5,6,7,8]
n=8
for i in range(1,n+1):
    if i not in list:
        print(i)

#find largest and smallest from tuple
tuple=(12,54,3,5,76,87)
large=tuple[0]
small=tuple[0]
for i in tuple:
    if i>large:
        large=i
    if i<small:
        small=i           
print(large)
print(small)  

#a number how many time appeare
tup=(10,30,20,30,10,40,56,40)
num=30
count=0
for i in tup:
    if i==num:
        count+=1
print(count)        

#find common numbers from list using set
list1=[1,2,3,4]
list2=[1,6,7,3]
common= set(list1) & set(list2)
print(common)

#Armstrong number
num=132
temp=num
total=0
while temp>0:
    digit=temp%10
    total=total+digit**3
    temp=temp//10
if num==total:
    print("armstrong")
else:
    print("not a armstrong")     
