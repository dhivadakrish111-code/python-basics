class fathar():
    def mobile(self):
        print("fathar mobile")

class son():
    def labtop(self):
        print("son labtop")


class sistr(son,fathar):
    def tablet(self):
        print("sister tablet")

h1=fathar()
h2=son()
h3=sistr()


h3.mobile()