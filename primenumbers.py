a=int(input("enter the number which is to be checked whether it is prime number or not=  "))
c=0
for i in range(1,a+1):
    if a%i==0:
        c+=1
if c==2:
    print (a, "is a prime number")
else:
    print(a, "is not a prime number")
