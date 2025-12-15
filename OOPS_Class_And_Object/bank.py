
class account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no =acc
    
    # DEBIT METHOD
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("Total balance = ", self.get_balance())
        
        
    # CREDIT METHOD
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("Total balance = ", self.get_balance())
        
        
    # RETURN BALANCE 
    def get_balance(self):
        return self.balance
        
     
debit_amt=float(input("Enter a amount you want to debit : "))

credit_amt=float(input("Enter a amount you want to credit : "))





acc1= account(100000, 1748072)
acc1.debit(debit_amt)
acc1.credit(credit_amt)
# print(acc1.balance)
# print(acc1.account_no)
# print(acc1.debit)
# print(acc1.credit)