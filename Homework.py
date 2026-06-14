
class vehicle:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
class bus(vehicle):
    def __init__(self,name,payment):
        self.payment=payment
        super().__init__(name)
lf=bus("fare is",27)
lf.display()