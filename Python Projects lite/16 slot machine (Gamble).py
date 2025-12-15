#Slot machine using python
import random
import time as t


def spin_row():
    symbol = ["🚀", "🔍", "📺", "⌚", "⭐", "🚨"]
    return [random.choice(symbol) for _ in range(3)]
    
    

def print_row(row):
    print("┌──────────────┐")
    print( "│ " + " │ ".join(row) + " │")
    print("└──────────────┘")


def get_payout(row,  bet_amount):
    if row[1] == row[2] == row[0]:
        if row[1]== "⭐":
            return bet_amount * 50
                 
            
        elif row[1]== "🚀":
            return bet_amount * 40
                           
            
        elif row[1]== "⌚":
            return bet_amount * 20
            
            
        elif row[1]== "📺":
            return bet_amount * 30
            
            
        elif row[1]== "🔍":
            return bet_amount * 10
        
        elif row[1]== "🚨":
            return bet_amount * 5
        
    elif row[1] == row[2] or row[1] == row[0] or row[0] == row[2]:
        return bet_amount * 2
        
    else:
        return 0 
            


def main():
    balance = 100
    print("___________________________________________________")
    print("------------Welcome to Python slots----------------")
    print("Symbols:    ⭐   🚀   🔍   📺   ⌚   🚨")
    print("___________________________________________________")
    
    
    while True:
        print(f"Your current balance is ${balance:.2f}")
        bet_amount = input("Enter an amount to bet: $")
        print("___________________________________________________")
        
        if not bet_amount.isdigit():
            print("Please enter a valid input.")
            continue
        
        bet_amount = float(bet_amount)   
        
        if bet_amount < 1:
            print("Bet must be greater than $0.")
            continue
        
        if bet_amount > balance:
            print("Insufficient funds. Try again!")
            continue
        
        
        balance -= bet_amount
        
        row = spin_row()
        
        print("Spinning.................", end="*")
        t.sleep(2)
        print()
        
        print_row(row)
        print()
        
        payout = get_payout(row, bet_amount)
        
        
        if payout>0:
            print(f"Congratulation, You Won ${payout:.2f}.")
            balance += payout
            
        
        else:
            print("Try again!, You have lost this round.")
            
        print(f"Your current balance is ${balance:.2f}.")
        print("___________________________________________________")
    
        
        
        try_again = input("Wanna spin again? (Y/N): ").upper()
        if try_again != "Y":
            print("Quitting................")
            t.sleep(3)
            print("Thank you for playing python slot game. Have a nice day!")
            break
        print("___________________________________________________")
        print()
        
        
        

if __name__ == "__main__":
    main()