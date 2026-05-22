a=int(input("please enter the number whose multiplication table is to be found:"))
b=int(input("enter the number till which the table is to be found.......     for e.g:-  if u enter  3, the table will show 3 values"))
for i in range (1,b+1):
    h=i*a
    print(a, "*" ,i, "=",h)
