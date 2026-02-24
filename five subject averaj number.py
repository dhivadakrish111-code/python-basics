a=int(input("enter your tamil mark:"))
b=int(input("enter your english mark:"))
c=int(input("enter your physci mark: "))
d=int(input("enter your chemistry mark:"))
e=int(input("enter your maths mark:"))
f=(a+b+c+d+e)/5
if(f>35):
    print("add extra subject")
else:
    print("no to add course")