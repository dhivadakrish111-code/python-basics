class student:
    name="dhiva anandi"
    def __init__(self):
        self.regnumber=""
        self.department=""
    def display(self):
        print("regnumber;",self.regnumber)
        print("department;",self.department)
        print("name;",self.name)
s1=student()
s1.regnumber="12345678"
s1.department="CSE"
s1.display()

s2=student()
s2.regnumber="622623104001"
s2.department="AI"

s2.display()
