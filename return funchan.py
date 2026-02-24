Us_username="dhiva"
us_userposswourd="dhiva@123"

uname=input("enter your name;")
uposswored=input("enter your posswored;")

def veledation():
    if (Us_username==uname and us_userposswourd==uposswored):
        return True
    else:
        return False
    
da=veledation()
print(da)