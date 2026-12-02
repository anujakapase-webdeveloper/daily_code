'''li=[1,2,3,4,5,6]
count=0
for i in range(li,li+1):
    count+=1
if count==2:
    print("prime")  
else:
    print("not a prime")  '''  


list = [1, 2, 3, 45, 6]
prime = []

for n in list:
    if n > 1:
        is_prime = True
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                is_prime = False
                break
        if is_prime:
            prime.append(n)

print(prime) 