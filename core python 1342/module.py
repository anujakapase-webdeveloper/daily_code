#module
#user defined module
import math
print("square roor:",math.sqrt(3))
print("factorail-->",math.factorial(4))
print("ceiling-->",math.ceil(7.45))
print("floor-->",math.floor(9.23))

#using from
from math import floor,factorial,sqrt
print("sqrt root -->",sqrt(4))
print("floor-->",floor(78.8))
print("factorial-->",factorial(7))

# using import math as m
import math as m

print("squere root of 8-->",m.sqrt(8))
print("factorial of 8-->",m.factorial(8))

#using *
from  math import *
print("squere roor",sqrt(9))
print("factorial-->",factorial(67))



#random module
import random

#random
print(random.random())#it gives random number

#randint 
print(random.randint(1,20))#it will return number within 1  to 20

#randomchoice
list=[56,87,23,98]
print(random.choice(list))#it will return one number from list 

#randomchoices
print(random.choices(list))#it will return a list with a random number within  a list

#sample
print(random.sample(list,2))#it will be return multiple unique random numbers

#uniform
print(random.uniform(1,10))#it will be return random decimal number within a range


#datetime module
#datetime.now
import datetime
print(datetime.datetime.now())

#date today
print(datetime.date.today())

#datetime now().year
print(datetime.datetime.now().year)

#dateime now().month
print(datetime.datetime.now().month)

#datetimr now().day
print(datetime.datetime.now().day)

#datetime now().time
print(datetime.datetime.now().time())

#timedelta
print(datetime.timedelta())
