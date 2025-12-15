# Creating Food cart
import time as t

food_menu = {
    "Appetizers": {
        "Spring Rolls": 150,
        "Garlic Bread": 120,
        "Chicken Wings": 280,
        "Nachos": 250,
        "Samosa": 40
    },
    "Main Course": {
        "Grilled Chicken": 450,
        "Veggie Burger": 220,
        "Beef Steak": 750,
        "Margherita Pizza": 400,
        "Pasta Alfredo": 350
    },
    "Desserts": {
        "Chocolate Cake": 180,
        "Ice Cream": 120,
        "Cheesecake": 220,
        "Gulab Jamun": 100,
        "Brownie": 160
    },
    "Beverages": {
        "Coffee": 80,
        "Tea": 40,
        "Lemonade": 60,
        "Mango Lassi": 120,
        "Coca-Cola": 50
    }
}

cart = []
total = 0

print("______________________________________________________")
print("-------------------- FOOD MENU -----------------------")
for foods, sets in food_menu.items():
    print(f"\n{foods}:")
    for food, price in sets.items():
        print(f"{food:20}: Rs.{price:.2f}")
print("______________________________________________________")

def find_food_price(food_name):
    """Find food item and return its price, or None if not found"""
    for category, items in food_menu.items():
        for food, price in items.items():
            if food.lower() == food_name.lower():
                return price
    return None

while True:
    user_order = input("Enter a food (q for quit): ")
    price  = find_food_price(user_order)
    if user_order.lower() == "q":
        print("Quitting Menu............................")
        t.sleep(2)
        break
    
    if price is not None:
        cart.append(user_order)
        total += price
        
    else:
        print(f"{user_order} not found in menu! Please check the spelling and try again.")
print("______________________________________________________")
print("---------------------YOUR CART------------------------")
print("Food Items :", end=" ")
for items in cart:
    print(items, end="   ")

print()
print (f"The total amount of cart is Rs.{total}")