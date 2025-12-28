#Write a program to find whether a given username contains less than 10
#characters or not.
username=input("Enter your username:")
if(len(username))<10:
    print("The username contains less then 10 characters")
else:
    print("The username contains not less than 10 characters")