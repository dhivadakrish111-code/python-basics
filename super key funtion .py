class fathar():
    def __init__(self):
        super().__init__()
        print("fathar")
    def display(self):
         print("dhivakar")

class mother():
    def __init__(self):
        super().__init__()
        print("mother")
    def display(self):
         print("dhivakar")

class son(fathar):
    def __init__(self):
        super().__init__()
        print("son")

    def display(self):
         print("anandi")

h1=son()

    