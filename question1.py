# Write  a program to find the greatest of four numbers entered by the User
a=int(input("Enter any number:"))
b=int(input("Enter any number:"))
c=int(input("Enter any number:"))
d=int(input("Enter any number:"))
if(a>b) and (a>c) and(a>d):
    print("Greater is:",a)
elif(b>a) and (b>c)and (b>d):
    print("Greatest is",b)
elif(c>a) and(c>b)and(c>d):
    print("Greatest is",c)
else:
    print("Greatest is",d)
