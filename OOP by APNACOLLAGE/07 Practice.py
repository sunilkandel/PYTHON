#Create an account class with two attributes: Balance and Account No.


class Accounts:
    
    def __init__(self, AccNo, balance):
        self.AccNo = AccNo
        self.balance = balance
        
    def BalCheck(self):
        print(f"Dear Customer, Your Account {self.AccNo} has Rs.{self.balance:.2f}")
        
        

        
Acc = Accounts(88484580348348, 8800000)
Acc.BalCheck()
          
        
        
        