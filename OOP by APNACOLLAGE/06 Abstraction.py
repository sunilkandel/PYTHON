# Hiding the implementation detail of a class and only showing the essential feature to the user 

class car:
    
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
        
    def start(self):
        self.acc = True
        self.clutch = True
        print("Car starting.......")
        
c = car().start()


#Encapsulation means wrapping data and function into a single unit (Object). The Method we used until now is encapsulation.