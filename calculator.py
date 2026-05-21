b=int(input("enter the first number"))
c=int(input("enter the second number"))
print(" PRESS 1 FOR ADDITION, 2 FOR SUBTRACTION, 3 FOR MULTIPLICATION, 4 FOR DIVISION")
g=int(input("select operator:"))
if g==1:
    print(b+c)
elif g==2:
    print(b-c)
elif g==3:
    print(b*c)
elif g==4:
    print(b/c)
else:
    print("invalid operator entered");
  
