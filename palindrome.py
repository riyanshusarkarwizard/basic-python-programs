n=int(input("enter the number which is to be checked whether it is palindrome or not=   "))
r=0
t=n
while n>0:
    d=n%10
    r=r*10+d
    n=n//10
if r==t:
    print(t, "is a palindrome number")
else:
    print(t, "is not a palindrome number")
