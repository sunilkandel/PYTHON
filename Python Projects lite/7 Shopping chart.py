# Food Shopping Chart using list
import time


foods = []
prices = []
total = 0


while True:
    food = input("Enter a food to buy (q for quit): ")
    if food.lower() == "q":
        print ("Billing your Foods, Please Wait a sec..............!!" , end ="")
        time.sleep(3)
        break
    else:
        price = float(input(f"Enter the price for {food}: $"))
        foods.append(food)
        prices.append(price)
        

print()
print("\n-----------Your Chart-----------")

for food in foods:
    print(f"'{food}'", end=" ")

for price in prices:
    total += price
    

print()
print(f"Your total amount is: ${total:.2f}")