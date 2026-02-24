class labtop:
    def __init__(self,brd,prc,pic,rm):
       self.brand=brd
       self.procsser=prc
       self.price=pic
       self.ram=rm
    def display(self):
        print("brand;",self.brand)
        print("procsser;",self.procsser)
        print("price;",self.price)
        print("ram;",self.ram)

hp=labtop("hp","i5","40000","32GB")
dell=labtop("dell","i7","60000","45GB")
lenovo=labtop("lenovo","i7","85000","218GB")

hp.display()
dell.display()
lenovo.display()