# Write a program to find out whether a student has passed or failed 
# if it requires a total of 40% and at least 33% in each subject to pass. 
# Assume 3 subjects and take marks as an input from the user.
a1=int(input("Enter a marks of a Maths:  "))
a2=int(input("Enter a marks of a English:"))
a3=int(input("Enter a marks of a Science:"))
a4=int(input("Enter a marks of a local:"))
a5=int(input("Enter the marks of social:"))
a6=int(input("Enter the marks of Health:"))
a7=int(input("Enter the marks of Nepali:"))
total_percentage=(100*(a1+a2+a3+a4+a5+a6+a7))/700
if(total_percentage>=40 and a1>=33 and a2>=33 and a3>=33 and a4>=33 and a5>=33 and a6>=33 and a7>33):
    print("Congraluations YOu are passed",total_percentage)
else:
    print("Sorry you are failed",total_percentage)
    
if(total_percentage>=40 and total_percentage<50):
    print("You have GOt C grades")
elif(total_percentage>=50 and total_percentage<60):
    print("You have GOt C+ grades")
elif(total_percentage>=60 and total_percentage<70):
    print("You have GOt B grades")
elif(total_percentage>=70 and total_percentage<80):
    print("You have GOt B+ grades")
elif(total_percentage>=80 and total_percentage<90):
    print("You have GOt A grades")
elif(total_percentage>=90 and total_percentage<=100):
    print("You have GOt A+ grades")

       