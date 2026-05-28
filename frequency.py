#WRITE A PROGRAM IN PHYTHON TO COUNT THE FREQUENCIES OF CONSONANTS, VOWELS, DIGITS, SPACES IN A STRING


n=input("PLEASE ENTER THE STRING::    ")
v=c=d=s=0
for c in n:
    if c.lower() in 'aieou':
        v=v+1
    elif c.isaplha():
        c=c+1
    elif c.isdigit():
        d=d+1
    elif c == " ":
        s=s+1
print("VOWELS=  ",v)
print("CONSONANTS=  ",c)
print("DIGITS=   ",d)
print("SPACES=  ",s)
