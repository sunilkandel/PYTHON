# Banking program using python (Total amount, debit amount, and credit amount)
import time as t


def show_balance(balance):
    print("Processing...............")
    t.sleep(3)
    print("_____________________________________________________________")
    print(f"Your current balance is : Rs.{balance:.2f}.")
    print()
    

def deposit (balance):
    amount_deposit = float(input("Enter an amount to be deposited: "))
    print("Processing...............")
    t.sleep(3)
    if amount_deposit >0:
        balance += amount_deposit
        print("_____________________________________________________________")
        print(f"Rs.{amount_deposit:.2f} deposited successfully.")
        print(f"Your current balance is Rs.{balance:.2f}.")
        return balance
    else:
        print("Amount cannot be zero or less than zero.")
        
    print()


def withdraw(balance):
    amount_withdraw = float(input("Enter an amount to be withdrawn: "))
    print("Processing...............")
    t.sleep(3)
    print("_____________________________________________________________")

    if amount_withdraw <= 0:
        print("Amount must be greater than zero.")
        
        
    elif amount_withdraw <= balance:
        balance -= amount_withdraw
        print(f"Rs.{amount_withdraw:.2f} withdrawn successful.")
        print(f"Your current balance is: Rs.{balance}.")
        return balance
        
    else:
        print(f"Insufficient Balance! Your current balance is Rs.{balance:.2f}.")
        
    print()



def main():
    balance = 200000
    is_running = True

    print("welcome to our banking system")
    print()

    while is_running:
        print("_____________________________________________________________")
        print("--------------------- Banking Program -----------------------")
        print("1. Show Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("_____________________________________________________________")
        
        user_choice = input("Enter your choice (1-4): ")

        if user_choice == "1":
            balance = show_balance(balance)
            
        elif user_choice == "2":
            balance = deposit(balance)
            
        elif user_choice == "3":
            balance = withdraw(balance)
            
        elif user_choice == "4":
            print("Exiting....................", end="")
            t.sleep(2)
            is_running = False
        
        else : print(" Invalid choice! please enter a valid option (1-4).")
    
    print("Thank you for using our service. Have a nice day sir/miss.")



# Run the program
if __name__ == "__main__":
    main()