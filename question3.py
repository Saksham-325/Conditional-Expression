#A spam comment is defined as a text containing following keywords:
#“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
#to detect these spams.
a="Make a lot of money"
b="buy now"
c="Subscribe this "
d="click this"
message=input("Enter your comment:")
if(a in message or b in message or c in message or d in message):
    print("This is Spam")
else:
    print("This is not a spam")