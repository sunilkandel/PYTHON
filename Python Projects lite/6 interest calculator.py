# Python Compound Python Calculator

p = 0   #
t = 0
r = 0

# formula = p(1+r/n)**t

while p==0:
    try:
        p = float(input("Enter a principle amount: "))
        if p<=0:
            print("Principle amount cannot be less than or equal to zero")
    except Exception as e:
        print("Invalid input!! Please enter a valid input.")


while r==0:
    try:
        r = float(input("Enter the interest rate: "))
        if r<=0: 
            print("Rate amount cannot be less than or equal zero")
    except Exception as e:
        print("Invalid input!! Please enter a valid input.")
        
        
while t==0:
    try:
        t = int(input("Enter the time in year: "))
        if t<=0:
            print("Time cannot be less than or equal to zero")
    except Exception as e:
        print("Invalid input!! Please enter a valid input.")



total = p * (( 1 + r/100 ) **t )
# total2 = p * pow((1 + r/100), t)
profit = total - p

print(f"Total amount: Rs.{total:.2f}")
print(f"Total Profit: Rs.{profit:.2f}")
# print(f"Total amount: Rs.{total2:.2f}")
# print(round(total,3), round(total2,3))