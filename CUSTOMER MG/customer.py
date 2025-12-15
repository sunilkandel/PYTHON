

import os
import time
from datetime import datetime

# def validate_user(username, password):
#     """Check if the user already exists and return their role if found."""
#     try:
#         with open("users.txt", "r") as file:
#             for line in file:
#                 data = line.strip().split(",")
#                 if len(data) != 3:  # Skip invalid lines
#                     continue
                
#                 stored_username, stored_password, stored_role = data

#                 if username == stored_username and password == stored_password:
#                     return stored_role  # Return the existing role (if already registered)
#     except FileNotFoundError:
#         pass  # If file doesn't exist, assume user is new

#     return None  # User not found
USERS_FILE = "users.txt"
MENU_FILE = "menu.txt"
ORDERS_FILE = "orders.txt"
INGREDIENTS_FILE = "ingredients.txt"
FEEDBACK_FILE = "feedback.txt"


def register_customer():
    username = input("Enter a new username: ").strip()
    password = input("Enter a password: ").strip()
    user_role = validate_user(username, password)
    
    if user_role:
        print(f"\nWelcome, {username}! You are logged in as {user_role}.")
        time.sleep(1)
        return username, user_role
    
    if not user_role:
        user_role = "Customer"  # Assign default role
        
    # Store user credentials in the correct order: username,password,role
    with open("users.txt", "a") as file:
        file.write(f"{username},{password},{user_role}\n")  # Fixed order
    
    print("Registration successful! You are registered as a Customer.")
    return username, user_role


def validate_user(username, password):
    if not os.path.exists(USERS_FILE):
        return None
    
    with open(USERS_FILE, "r") as file:
        for line in file:
            user_data = line.strip().split(",")
            if len(user_data) >= 3:
                stored_username, stored_password, role = user_data[0], user_data[1], user_data[2]
                if username == stored_username and password == stored_password:
                    return role

def customer_menu(username):
    while True:
        print(f"\n===== CUSTOMER MENU ({username}) =====")
        print("1. View Menu")
        print("2. Place Order")
        print("3. View My Orders")
        print("4. Send Feedback")
        print("5. Logout")
        choice = input("Enter choice: ")
        if choice == "1":
            browse_menu()
        elif choice == "2":
            place_order(username)
        elif choice == "3":
            view_my_orders(username)
        elif choice == "4":
            send_feedback(username)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")
            
def browse_menu():
    print("\n===== MENU =====")
    with open(MENU_FILE, "r") as file:
        for line in file:
            print(line.strip())

def place_order(username):
    browse_menu()
    order_items = input("Enter items (comma-separated): ")
    total_price = len(order_items.split(",")) * 10  # Assume fixed price for simplicity
    with open(ORDERS_FILE, "a") as file:
        file.write(f"{username},{order_items},{total_price},{datetime.now()},Pending\n")
    print("Order placed successfully!")

def view_my_orders(username):
    print("\n===== YOUR ORDERS =====")
    with open(ORDERS_FILE, "r") as file:
        for line in file:
            order_data = line.strip().split(",")
            if order_data[0] == username:
                print(f"Items: {order_data[1]}, Total: {order_data[2]}, Date: {order_data[3]}, Status: {order_data[4]}")

def send_feedback(username):
    rating = input("Rate us (1-5): ")
    comment = input("Leave a comment: ")
    with open(FEEDBACK_FILE, "a") as file:
        file.write(f"{username},{rating},{comment},{datetime.now()}\n,{comment} \n ")
    print(f" Thank you Mr/Mrs/Ms {username} for your feedback! ❤️")

def chef_menu():
    while True:
        print("\n===== CHEF MENU =====")
        print("1. View Orders")
        print("2. Update Order Status")
        print("3. Request Ingredients")
        print("4. View Ingredient Requests")
        print("5. Logout")
        choice = input("Enter choice: ")
        if choice == "1":
            view_orders()
        elif choice == "2":
            update_order_status()
        elif choice == "3":
            request_ingredients()
        elif choice == "4":
            view_ingredient_requests()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def view_orders():
    print("\n===== CUSTOMER ORDERS =====")
    with open(ORDERS_FILE, "r") as file:
        for line in file:
            print(line.strip())

def update_order_status():
    order_id = input("Enter Order ID to update: ")
    updated_orders = []
    found = False
    with open(ORDERS_FILE, "r") as file:
        for line in file:
            order_data = line.strip().split(",")
            if order_data[0] == order_id:
                found = True
                new_status = input("Enter new status (In Progress / Completed): ")
                order_data[4] = new_status
            updated_orders.append(",".join(order_data))
    if found:
        with open(ORDERS_FILE, "w") as file:
            for order in updated_orders:
                file.write(order + "\n")
        print("Order status updated successfully!")
    else:
        print("Order ID not found.")

def request_ingredients():
    ingredient = input("Enter ingredient name: ")
    quantity = input("Enter quantity: ")
    with open(INGREDIENTS_FILE, "a") as file:
        file.write(f"{ingredient},{quantity},Pending\n")
    print("Ingredient request submitted successfully!")

def view_ingredient_requests():
    print("\n===== INGREDIENT REQUESTS =====")
    with open(INGREDIENTS_FILE, "r") as file:
        for line in file:
            print(line.strip())

