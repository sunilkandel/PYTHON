import os
import time
from datetime import datetime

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
    with open(USERS_FILE, "a") as file:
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
    return None  # Added explicit return None if user not found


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
    try:
        with open(MENU_FILE, "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("Menu file not found. Please create a menu first.")
        # Create a default menu if it doesn't exist
        with open(MENU_FILE, "w") as file:
            file.write("1. Burger - $10\n")
            file.write("2. Pizza - $10\n")
            file.write("3. Pasta - $10\n")
            print("Default menu created. Please run the option again.")

def place_order(username):
    browse_menu()
    order_items = input("Enter items (comma-separated): ")
    total_price = len(order_items.split(",")) * 10  # Assume fixed price for simplicity
    with open(ORDERS_FILE, "a") as file:
        file.write(f"{username},{order_items},{total_price},{datetime.now()},Pending\n")
    print("Order placed successfully!")

def view_my_orders(username):
    print("\n===== YOUR ORDERS =====")
    try:
        with open(ORDERS_FILE, "r") as file:
            orders_found = False
            for line in file:
                order_data = line.strip().split(",")
                if order_data[0] == username:
                    orders_found = True
                    print(f"Items: {order_data[1]}, Total: ${order_data[2]}, Date: {order_data[3]}, Status: {order_data[4]}")
            if not orders_found:
                print("You have no orders yet.")
    except FileNotFoundError:
        print("No orders found.")

def send_feedback(username):
    rating = input("Rate us (1-5): ")
    comment = input("Leave a comment: ")
    with open(FEEDBACK_FILE, "a") as file:
        # Fix the format - remove extra comma and newline
        file.write(f"{username},{rating},{comment},{datetime.now()}\n")
    print(f"Thank you dear customer ({username}) for your feedback! ❤️")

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
    try:
        with open(ORDERS_FILE, "r") as file:
            orders = file.readlines()
            if not orders:
                print("No orders found.")
                return
            for i, line in enumerate(orders):
                print(f"Order #{i+1}: {line.strip()}")
    except FileNotFoundError:
        print("No orders found.")

def update_order_status():
    view_orders()  # Show orders first so chef can see order numbers
    order_num = input("Enter Order # to update: ")
    try:
        order_num = int(order_num) - 1  # Convert to 0-based index
        updated_orders = []
        found = False
        
        with open(ORDERS_FILE, "r") as file:
            orders = file.readlines()
            
        if 0 <= order_num < len(orders):
            found = True
            order_data = orders[order_num].strip().split(",")
            print(f"Current status: {order_data[4]}")
            new_status = input("Enter new status (In Progress / Completed): ")
            order_data[4] = new_status
            orders[order_num] = ",".join(order_data) + "\n"
            
        if found:
            with open(ORDERS_FILE, "w") as file:
                file.writelines(orders)
            print("Order status updated successfully!")
        else:
            print("Invalid order number.")
    except (ValueError, IndexError):
        print("Invalid input. Please enter a valid order number.")

def request_ingredients():
    ingredient = input("Enter ingredient name: ")
    quantity = input("Enter quantity: ")
    with open(INGREDIENTS_FILE, "a") as file:
        file.write(f"{ingredient},{quantity},Pending\n")
    print("Ingredient request submitted successfully!")

def view_ingredient_requests():
    print("\n===== INGREDIENT REQUESTS =====")
    try:
        with open(INGREDIENTS_FILE, "r") as file:
            requests = file.readlines()
            if not requests:
                print("No ingredient requests found.")
                return
            for line in requests:
                print(line.strip())
    except FileNotFoundError:
        print("No ingredient requests found.")

def login():
    print("\n===== LOGIN =====")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    role = validate_user(username, password)
    
    if role:
        print(f"\nWelcome back, {username}! You are logged in as {role}.")
        time.sleep(1)
        return username, role
    else:
        print("Invalid credentials or user not found.")
        return None, None

def main():
    # Create necessary files if they don't exist
    for file in [USERS_FILE, MENU_FILE, ORDERS_FILE, INGREDIENTS_FILE, FEEDBACK_FILE]:
        if not os.path.exists(file):
            open(file, "w").close()
            
    while True:
        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. Login")
        print("2. Register as Customer")
        print("3. Exit")
        choice = input("Enter choice: ")
        
        if choice == "1":
            username, role = login()
            if username:
                if role.lower() == "customer":
                    customer_menu(username)
                elif role.lower() == "chef":
                    chef_menu()
                else:
                    print(f"No menu defined for role: {role}")
        elif choice == "2":
            username, role = register_customer()
            if username:
                customer_menu(username)
        elif choice == "3":
            print("Thank you for using our system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()