# Create method for debit, credit and printing the balance

class Accounts:
    
    def __init__(self, bal, acc):
        self.bal = bal
        self.acc_num = acc
        
    def debit(self):
        amt = 20000
        self.bal -= amt
        print(f"Rs.{amt} is debited from your AccNo:{self.acc_num}.")
        return self.bal
    

    def credit(self):
        amt = 10000
        self.bal += amt
        print(f"Rs.{amt} is credited to your AccNo:{self.acc_num}.\n")
        return self.bal
        
        
    def BalCheck(self):
        print(f"Dear Customer, Your Account {self.acc_num} has Rs.{self.bal:.2f}\n")
        
        
        
acc = Accounts(100000, 456234528945)
acc.debit()
acc.credit()
acc.BalCheck()