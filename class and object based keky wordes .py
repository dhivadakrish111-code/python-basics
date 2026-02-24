

class laptop:
    def __init__(self):
       self.ram=""
       self.prosesor=""
    def display(self):
        print("ram;,",self.ram)
        print("proseser;",self.proseser)

dell=laptop()
hp=laptop()

dell.ram="15gb"
dell.proseser="i5"

hp.ram="18gb"
hp.proseser="i7"
print("dell;")
hp.display()
print("hp;")
hp.display()