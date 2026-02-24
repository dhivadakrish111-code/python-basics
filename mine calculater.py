a=int(input("a:"))
b=int(input("b:"))
operation=input("add/mul/div/sub:")
if(operation=="add"):
    print(a+b)
elif(operation=="div"):
    print(a/b)
elif(operation=="mul"):
    print(a*b)
elif(operation=="sub"):
    print(a-b)
else:
    print("invalide operation")