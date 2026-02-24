a=[]
print("enter your 10 numbers:")
for i in range(10):
    num=int(input("enter number"+str(i)))
    a.append(num)
print(a)

b=0
for i in a:
    b=b+i
print(b)