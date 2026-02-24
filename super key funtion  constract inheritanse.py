
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class stafe(person):
    def __init__(self, name, age, dept, course):
        super().__init__(name, age)
        self.dept = dept
        self.course = course
    def display(self):
        print( self.name,self.age,self.dept,self.course)

s1=stafe("Anandi","20","ece","es&iot")
s1.display()