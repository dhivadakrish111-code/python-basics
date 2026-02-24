class fathar():
    def mobile(self):
        print("fathar mobile")

class son(fathar):
    def labtop(self):
        print("son labtop")

class sistr(son,fathar):
    def tablet(self):
        print("sister tablet")

h1=son()
h2=sistr()

h2.mobile()