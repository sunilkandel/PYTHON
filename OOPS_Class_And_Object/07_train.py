from random import randint

class Train:
    trainNo =  randint(1001,9999 )
    # def __init__(self, TrainNo):
    #     self.TrainNo = TrainNo
        
    def book(self, fro, to):
        print(f"Ticket is booked in train no : {self.trainNo} from {fro} to {to}")
        
    def getStatus(self):
        print(f"Train no : {self.trainNo} is running on time")
    
    def getPrice(self, fro, to):
        print(f"Ticket Price in Train No: {self.trainNo} from {fro} to {to} is {randint(225, 3000)}")
        
    

    
   
cal = Train()
cal.book("Kathmandu", "Pokhara")
cal.getStatus()
cal.getPrice("Kathmandu", "Pokhara")


