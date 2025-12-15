import time
import os
import getpass
from datetime import datetime
from manager_functions import display_menu, default_menu, load_menu, save_menu 
import re

# Global variables
users = {}
MAX_CYCLES = 3  # Maximum login attempts
ATTEMPTS_PER_CYCLE = 2  # Attempts allowed per cycle
PENDING_TIMES = [10, 15, 20]  # Wait times after failed attempts
menu = default_menu()
load_menu()
save_menu()

# Display the customer menu
def customer_menu(username):
    """Display the customer menu and handle user choices."""
    order_time = 0
    total_price = 0
    while True:
        print("\n====================================================")
        print("------- Delicious Restaurant Customer Menu ---------")
        print("1. Show menu")
        print("2. Order Food")
        print("3. Show order status")
        print("4. Cancel order")
        print("5. Add Favorite Food")
        print("6. show Favorite Foods")
        print("7. Update profile")
        print("8. Send feedback")
        print("9. Exit")
        print("====================================================\n")
        choice = input("Choose an option (1-9): ")

        if choice == '1':
            show_menu()
        elif choice == '2':
            order_food(username)
        elif choice == '3':
            show_status_order() 
        elif choice == '4':
            cancel_order(username)
        elif choice == '5':
            add_favorite(username)
        elif choice=='6':
            view_favorite_foods(username)
        elif choice == '7':
            update_profile(username)
        elif choice == '8':
            send_feedback(username)
        elif choice == '9':
            confirm = input("Are you sure you want to exitt? (yes/no): ").strip().lower()
            if confirm == "yes":
                print("Exiting...")
                exit()
        else:
            print("Invalid choice, try again.")

# Press any key to go back
def press_any_key_to_go_back():
    """Prompt the user to press any key to go back to the previous menu."""
    input("\nPress any key to go back...\n")


# Load user data from file from customers.txt
def load_users():
    """Load user data from 'customers.txt' into the users dictionary."""
    try:
        with open('customers.txt', 'r') as file:
            lines = file.readlines()
            for line in lines:
                line = line.strip()
                if line:
                    parts = line.split(',')
                    if len(parts) == 3:
                        username, password, post = parts
                        users[username] = {'password': password, 'post': post}
    except FileNotFoundError:
        pass

# Save user data to customer.txt file
def save_users():
    """Save the current users dictionary to 'customers.txt'."""
    with open('customers.txt', 'a') as file:
        for username, data in users.items():
            file.write(f"{username},{data['password']},{data['post']}\n")

# Save customer details to a customer_detail.txt file
def save_customer_details(username, password, customer_id, address, phone_no):
    """Save customer details to 'customer_details.txt'."""
    try:
        with open('customer_details.txt', 'a+') as file:
            file.seek(0)
            lines = file.readlines()
            if len(lines) == 0:
                file.write("=" * 50 + "\n")
                file.write("=============== CUSTOMER DETAILS ===============\n")
                file.write("=" * 50 + "\n")
            file.write(f"\nUsername: {username}\n")
            file.write(f"Customer ID: {customer_id}\n")
            file.write(f"Password: {password}\n")  # Note: Store securely in real systems!
            file.write(f"Address: {address}\n")
            file.write(f"Phone Number: {phone_no}\n")
            file.write("=" * 50 + "\n")
        print(f" Registration successful! Your Customer ID is {customer_id}")
    except Exception as e:
        print(f" Error: Unable to save customer details. {e}")

def password_valid(password):
    return len(password) >= 8

# Function to register a new customers
def customer_registration():
    """ *Registration function for New Customer*"""
    print("\n--------------------------------------")
    print("----- Register for a new account -----\n")
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists. Please choose another one.")
        return
    
    while True:
        password = getpass.getpass("Enter a password (More than 8-15 characters): ")
        
        if not password_valid(password):
            print("Password must be at least 8 characters long. Please try again.")
            continue

        confirm_password = getpass.getpass("Confirm your password: ")

        if password == confirm_password:
            break  # Exit loop if passwords match
        else:
            print("Passwords do not match. Please re-enter both password and confirmation.")


        
    Address = input ("Enter your address: ")
    
    while True:
        Phone_No = input("Enter your Phone Number (10-15 digit): ")
    
        if not Phone_No.isdigit():
            print(" Invalid input! Phone number must contain only digits.")
            continue
    
        if len(Phone_No) < 10 or len(Phone_No) > 15:
            print("⚠ Phone number must be between 10-15 digits. Try again.\n")
            continue
    
        break  

    post = 'Customer'
    customer_id = generate_customer_id()  # Generate a unique customer ID
    users[username] = {'password': password, 'post': post}
    save_users()  # Save login credentials
    save_customer_details(username, password, customer_id, Address, Phone_No)  # Save customer details with the unique ID
    
    print(f"Registration successful! Your Customer ID is {customer_id}\n")
    
        # Show full registration details
    print("\n🎉 Registration successful! Here are your details:")
    print("------------------------------------------------\n")
    print(f"Your Username: {username}")
    print(f"Your Customer ID: {customer_id}")
    print(f"Your Address: {Address}")
    print(f"Your Phone Number: {Phone_No}")
    print("------------------------------------------------")
    press_any_key_to_go_back()
    
    
    
# Generate a unique customer ID
def generate_customer_id():
    """Generate a unique customer ID based on existing IDs in 'customer_details.txt'."""
    if not os.path.exists('customer_details.txt'):
        return "C1"
    try:
        with open('customer_details.txt', 'r') as file:
            lines = file.readlines()
            customer_ids = [line.strip().split(": ")[1] for line in lines if "Customer ID:" in line]
            if customer_ids:
                last_id = max(int(cid.replace("C", "")) for cid in customer_ids if cid.startswith("C"))
                return f"C{last_id + 1}"
            else:
                return "C1"
    except FileNotFoundError:
        return "C1"

# Retrieve the Customer ID for a given username
def get_customer_id(username):
    """Retrieve the Customer ID for a given username from 'customer_details.txt'."""
    try:
        with open('customer_details.txt', 'r') as file:
            lines = file.readlines()
        for i in range(len(lines)):
            if lines[i].strip() == f"Username: {username}":
                for j in range(i, len(lines)):
                    if lines[j].startswith("Customer ID:"):
                        return lines[j].split(": ")[1].strip()
        return None
    except FileNotFoundError:
        return None

# Validate password length
def password_valid(password):
    """Check if the password is at least 8 characters long."""
    return len(password) >= 8

# Login function
def login_cus():
    """Handle user login with multiple attempts."""
    for cycle in range(MAX_CYCLES):
        for attempt in range(ATTEMPTS_PER_CYCLE):
            username = input("Enter your username: ")
            password = getpass.getpass("Enter your password: \n")

            if username in users and users[username]['password'] == password:
                print(f"Login successful!, Welcome {username}")
                customer_menu(username)
                return username
            else:
                remaining_attempts = ATTEMPTS_PER_CYCLE - (attempt + 1)
                print(f"Invalid credentials. {remaining_attempts} attempt(s) left in this cycle.")

        if cycle < len(PENDING_TIMES):
            print(f"Too many failed attempts. Please wait {PENDING_TIMES[cycle]} seconds before trying again.")
            time.sleep(PENDING_TIMES[cycle])

    print("Too many failed login attempts. Exiting...")
    exit()


def load_favorites(username):
    """Load the favorite foods of a given customer from the 'favourite.txt' file."""
    favorites = {}
    
    try:
        with open('favorites.txt', 'r') as file:
            for line in file:
                # Split the line into username and their favorites
                user, favs = line.strip().split(":", 1)
                if user.lower() == username.lower():
                    # Parse the favorites
                    favorite_items = [item.strip() for item in favs.split(",")]
                    favorites[user] = favorite_items
                    return favorite_items
    except FileNotFoundError:
        print("The favorites file is missing.")
    except Exception as e:
        print(f"Error loading favorites: {e}")
    
    return []

def view_favorite_foods(username):
    """Display the customer's favorite foods."""
    favorites = load_favorites(username)
    
    if not favorites:
        print(f"{username} has no favorite foods.")
    else:
        print(f"\n{username}'s Favorite Foods:")
        for item in favorites:
            print(f"- {item}")

def show_status_order():

    with open("orders.txt", "r", encoding="utf-8") as file:
        data = file.read()

    
    user_pattern = r"Username: (.+)"
    date_pattern = r"Order Date: ([\d-]+\s[\d:]+)"
    status_pattern = r"Status: (\w+)"

    
    usernames = re.findall(user_pattern, data)
    order_dates = re.findall(date_pattern, data)
    statuses = re.findall(status_pattern, data)

    
    for i in range(len(usernames)):
        print(f"Username: {usernames[i]}")
        print(f"Order Date: {order_dates[i]}")
        print(f"Status: {statuses[i]}")
        print("=" * 40)


def order_food(username):
    """Handle the ordering process for food items."""
    print("====================================================")
    print("----- Delicious Restaurant Available Foods Menu ----")
    display_menu()  # Display the menu
    total_price = 0
    orders = []
    
    while True:
        choice = input("Enter the item number to order (or type 'done' to finish): ").strip().lower()

        if choice == 'done':
            break  # Exit loop if user finishes ordering

        if not choice.isdigit():  # Ensure input is a valid number
            print("Invalid input! Please enter a valid item number.")
            continue
        
        choice = int(choice)  # Convert to integer safely after validation

        if choice not in menu:
            print("Invalid choice! Please try again.")
            continue

        while True:
            try:
                quantity = int(input(f"Enter the quantity for {menu[choice][0]}: "))  # Access item name
                if quantity > 0:
                    break
                else:
                    print("Quantity must be at least 1.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        total_price += menu[choice][1] * quantity  # Calculate total cost
        orders.append((menu[choice][0], quantity))  # Store order details

    if not orders:
        print("No items selected. Order canceled.")
        return 0, None

    # Display order summary
    print("\nYour Order Details:")
    for food_item, quantity in orders:
        print(f"{quantity}x {food_item}")
    print(f"Total Price: Rs. {total_price:.2f}")  # Show price correctly

    # Save the order with status
    order_status = "Pending"
    save_order(username, orders, total_price, order_status)

    print("Order placed successfully!\n")
    return total_price, time.time()

def save_order(username, orders, total_price, status):
    """Saves the order details into 'orders.txt'."""
    SEPARATOR = "=" * 50  # Consistent separator for readability
    order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open('orders.txt', 'a') as file:
        file.write(f"{SEPARATOR}\n")
        file.write(f"Username: {username}\n")
        file.write(f"Order Date: {order_date}\n")
        for food_item, quantity in orders:
            file.write(f"Food: {food_item}, Quantity: {quantity}\n")
        file.write(f"Total: Rs. {total_price}\n")
        file.write(f"Status: {status}\n")
        file.write(f"{SEPARATOR}\n")

# Show menu function
def show_menu():
    """Display the available food items in the menu."""
    print("====================================================")
    print("----- Delicious Restaurant Available Foods Menu ----")
    display_menu()  # Call the manager's display menu function
    print("====================================================")
    press_any_key_to_go_back()


def order_food(username):
    """Handle the ordering process for food items."""
    print("====================================================")
    print("----- Delicious Restaurant Available Foods Menu ----")
    display_menu()  # Display the menu
    total_price = 0
    orders = []
    
    while True:
        choice = input("Enter the item number to order (or type 'done' to finish): ").strip().lower()

        if choice == 'done':
            break  # Exit loop if user finishes ordering

        if not choice.isdigit():  # Ensure input is a valid number
            print("Invalid input! Please enter a valid item number.")
            continue
        
        choice = int(choice)  # Convert to integer safely after validation

        if choice not in menu:
            print("Invalid choice! Please try again.")
            continue

        while True:
            try:
                quantity = int(input(f"Enter the quantity for {menu[choice][0]}: "))  # Access item name
                if quantity > 0:
                    break
                else:
                    print("Quantity must be at least 1.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        total_price += menu[choice][1] * quantity  # Calculate total cost
        orders.append((menu[choice][0], quantity))  # Store order details

    if not orders:
        print("No items selected. Order canceled.")
        return 0, None

    # Display order summary
    print("\nYour Order Details:")
    for food_item, quantity in orders:
        print(f"{quantity}x {food_item}")
    print(f"Total Price:  ${total_price:.2f}")  # Show price correctly
    payment_method = process_payment(total_price)
    print(f"Thank you! Your payment method '{payment_method}' has been confirmed.")
    # Save the order with status
    order_status = "Pending"
    save_order(username,quantity,orders, total_price, order_status)

    print("Order placed successfully!\n")
    return total_price, time.time()

def save_order(username,quantity, orders, total_price, status):
    """Saves the order details into 'orders.txt'."""
    SEPARATOR = "=" * 50  # Consistent separator for readability
    order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open('orders.txt', 'a') as file:
        file.write(f"{SEPARATOR}\n")
        file.write(f"Username: {username}\n")
        file.write(f"Order Date: {order_date}\n")
        
        # Write the food items and their quantities
        for food_item, quantity in orders:
            file.write(f"Food: {food_item}, Quantity: {quantity}\n")
        
        file.write(f"Total: Rs. {total_price}\n")
        file.write(f"Status: {status}\n")
        file.write(f"{SEPARATOR}\n")

def process_payment(total_price):
    print("\nPlease select a payment method:")
    print("1. Cash in Hand")
    print("2. Online Payment")
    
    while True:
        choice = input("Enter your choice (1 or 2): ").strip()
        if choice == "1":
            print("\nYou selected: Cash in Hand")
            print("Please ensure you have the exact amount ready upon delivery.")
            time.sleep(1)  # Simulate a small delay
            print("Payment confirmed! Thank you.")
            return "Cash in Hand"
        
        elif choice == "2":
            print("\nYou selected: Online Payment")
            print("Please enter the following details:")
            
            # Simulate card details input (for demonstration only)
            card_number = input("Enter card number (16 digits): ").strip()
            cvv = input("Enter CVV (3 digits): ").strip()
            
            # Validate card details (basic validation)
            if len(card_number) != 16 or not card_number.isdigit():
                print("Invalid card number! Please enter a 16-digit number.")
                continue
            if len(cvv) != 3 or not cvv.isdigit():
                print("Invalid CVV! Please enter a 3-digit number.")
                continue
            
            # Simulate payment processing
            print("\nProcessing payment...")
            for _ in range(3):
                time.sleep(1)  # Simulate a delay
                print("...")
            
            print("Payment successful! Thank you.")
            return "Online Payment"
        
        else:
            print("Invalid choice! Please enter 1 or 2.")
     
def cancel_order(username):
    """Allows the customer to cancel pending orders."""
    SEPARATOR = "=" * 50
    orders = []
    pending_orders = []
    
    # Read the orders from the file
    with open('orders.txt', 'r') as file:
        lines = file.readlines()
    
    # Parse the orders and store them
    current_order = {}
    for line in lines:
        line = line.strip()
        if line == SEPARATOR:
            if current_order:
                orders.append(current_order)
            current_order = {}
        elif line.startswith("Username:"):
            current_order["username"] = line.split(":", 1)[1].strip()
        elif line.startswith("Order Date:"):
            current_order["order_date"] = line.split(":", 1)[1].strip()
        elif line.startswith("Food:"):
            food_item = line.split(":", 1)[1].strip().split(",")[0]
            quantity = int(line.split("Quantity:")[1].strip())
            if "foods" not in current_order:
                current_order["foods"] = []
            current_order["foods"].append((food_item, quantity))
        elif line.startswith("Total:"):
            current_order["total"] = float(line.split("Rs.")[1].strip())
        elif line.startswith("Status:"):
            current_order["status"] = line.split(":", 1)[1].strip().lower()  # Ensure it's in lowercase

    # Now filter out only the pending orders for the specified customer
    for order in orders:
        if order["username"] == username and order["status"] == "pending":  # Use lowercase status
            pending_orders.append(order)

    # If no pending orders found
    if not pending_orders:
        print("You have no pending orders to cancel.")
        return

    # Display pending orders
    print("Your Pending Orders:")
    for index, order in enumerate(pending_orders, start=1):
        print(f"{index}. Order Date: {order['order_date']}, Total: Rs. {order['total']}")

    # Ask user to select an order to cancel
    try:
        order_choice = int(input("Enter the number of the order you want to cancel (or '0' to exit): "))
        if order_choice == 0:
            print("Cancellation cancelled.")
            return
        if 1 <= order_choice <= len(pending_orders):
            selected_order = pending_orders[order_choice - 1]
            print(f"Cancelling order placed on {selected_order['order_date']} with total Rs. {selected_order['total']}")

            # Remove the selected order from the original list of orders
            orders = [order for order in orders if not (order["username"] == selected_order["username"] and order["order_date"] == selected_order["order_date"])]
            
            # Rewrite the orders to the file without the canceled order
            with open('orders.txt', 'w') as file:
                for order in orders:
                    file.write(f"{SEPARATOR}\n")
                    file.write(f"Username: {order['username']}\n")
                    file.write(f"Order Date: {order['order_date']}\n")
                    for food_item, quantity in order["foods"]:
                        file.write(f"Food: {food_item}, Quantity: {quantity}\n")
                    file.write(f"Total: Rs. {order['total']}\n")
                    file.write(f"Status: {order['status']}\n")  # Write status in lowercase
                    file.write(f"{SEPARATOR}\n")
            print("Your order has been successfully canceled and your payment have been refunded")
        else:
            print("Invalid choice. Please try again.")
    except ValueError:
        print("Invalid input! Please enter a valid number.")


def show_order_status(order_time):
    """Display the status of the current order."""
    time_left = max(0, 5 - (time.time() - order_time) // 60)
    if time_left == 0:
        print("Your order is Complete. Please enjoy your meal.")
    elif time_left > 2:
        print(f"Your order is processing. Please wait few minutes.")
    elif time_left == 5:
        print(f"Your order status is in pending.")
    else:
        print(f"Almost done! Order will be ready soon..")
    press_any_key_to_go_back()

# Save favorites to file
def save_favorites(username, favorites):
    """Save the user's favorite foods to 'favorites.txt'."""
    try:
        # Prepare the favorites string
        fav_strings = [f"{item['name']} (Rs. {item['price']})" for item in favorites]
        
        # Write back the updated favorites
        with open('favorites.txt', 'a') as file:
            file.write(f"{username}:{','.join(fav_strings)}\n")
        
        print(f"Favorites saved successfully for {username}.")
    
    except Exception as e:
        print(f"Error saving favorites: {e}")


# Add favorite food function
def add_favorite(username):
    """Allow users to mark food items as favorites."""
    print("====================================================")
    print("----------- Add items as your favorites ------------")
    
    # Display the menu
    display_menu()  # Use the imported function to display the menu

    # Get the user's current favorites or initialize an empty list if none
    user_favorites = load_favorites(username)  # Load existing favorites for the user

    print("----------------------------------------------------\n")
    
    while True:
        fav_choice = input("Enter item number to mark as favorite (or 'done' to finish): ")

        if fav_choice.lower() == 'done':
            break

        if fav_choice.isdigit():
            fav_choice = int(fav_choice)  # Convert input to integer to match the menu keys
            if fav_choice in menu:  # Ensure 'menu' is defined and contains the items
                item_name, item_price = menu[fav_choice]  # Extract the item name and price from the tuple
                # Check if the item is already in the user's favorites
                if item_name not in [item['name'] for item in user_favorites]:
                    user_favorites.append({"name": item_name, "price": item_price})
                    print(f"{item_name} added to favorites.")
                else:
                    print(f"{item_name} is already in your favorites.")
            else:
                print("Invalid choice! Please try again.")
        else:
            print("Invalid choice! Please enter a valid number.")
    
    # Save the updated favorites to the dictionary and file
    save_favorites(username, user_favorites)  # Save the updated favorites
    press_any_key_to_go_back()

def update_profile(username):
    """Allow users to update their profile details."""
    current_details = {"username": username, "customer_id": None, "password": None, "address": None, "phone": None}
    
    try:
        # Read the file and find the user's details
        with open('customer_details.txt', 'r') as file:
            lines = file.readlines()
        
        # Find the user's details in the file
        found = False
        for i in range(len(lines)):
            if lines[i].strip() == f"Username: {username}":
                # Read the next lines to extract profile details
                for j in range(i + 1, i + 5):  # Check the next 4 lines for details
                    if j < len(lines):
                        if lines[j].startswith("Customer ID:"):
                            current_details["customer_id"] = lines[j].split(": ")[1].strip()
                        elif lines[j].startswith("Password:"):
                            current_details["password"] = lines[j].split(": ")[1].strip()
                        elif lines[j].startswith("Address:"):
                            current_details["address"] = lines[j].split(": ")[1].strip()
                        elif lines[j].startswith("Phone Number:"):
                            current_details["phone"] = lines[j].split(": ")[1].strip()
                found = True
                break  # Stop after finding the user

        if not found:
            print("🚫 Error: Username not found.")
            return

    except FileNotFoundError:
        print("🚫 Error: Customer details file not found.")
        return

    # Display current profile details
    print("\n--- Your Current Profile Details ---")
    print(f"1. Username: {current_details['username']}")
    if current_details["customer_id"]:
        print(f"2. Customer ID: {current_details['customer_id']}")
    print(f"3. Password: {'*' * len(current_details['password']) if current_details['password'] else 'N/A'}")
    print(f"4. Address: {current_details['address']}")
    print(f"5. Phone Number: {current_details['phone']}")

    # Ask for updates
    new_password = getpass.getpass("Enter new password (leave blank to keep current): ")
    new_address = input("Enter new address (leave blank to keep current): ")
    new_phone = input("Enter new phone number (leave blank to keep current): ")

    # Update details only if user enters new values
    updated_lines = []
    for i in range(len(lines)):
        if lines[i].strip() == f"Username: {username}":
            updated_lines.append(f"Username: {username}\n")
            if current_details["customer_id"]:
                updated_lines.append(f"Customer ID: {current_details['customer_id']}\n")
            updated_lines.append(f"Password: {new_password if new_password else current_details['password']}\n")
            updated_lines.append(f"Address: {new_address if new_address else current_details['address']}\n")
            updated_lines.append(f"Phone Number: {new_phone if new_phone else current_details['phone']}\n")
        else:
            updated_lines.append(lines[i])

    # Write updated details back to the file
    with open('customer_details.txt', 'w') as file:
        file.writelines(updated_lines)
    
    print("Profile updated successfully!")


def send_feedback(username):
    """Allow users to send feedback about their experience."""
    customer_id = get_customer_id(username)
    if not customer_id:
        print("Error: Could not retrieve Customer ID. Try again!")
        return
    while True:
        rating = input("Enter your rating (1-5): ")
        if rating not in ['1', '2', '3', '4', '5']:
            print("Invalid rating! Please enter a number between 1 and 5.")
            continue
        break
    comments = input("Enter your comments: ")
    feedback_entry = f"Username: {username}\nCustomer ID: {customer_id}\nRating: {rating}\nComments: {comments}\n" + "-" * 40 + "\n"
    try:
        with open("feedback.txt", "a+") as file:
            file.seek(0)
            lines = file.readlines()
            if len(lines) == 0:
                file.write("======== FEEDBACK FROM CUSTOMERS ========\n")
            file.write(feedback_entry)
        print("Thank you for your feedback! It has been saved.")
        print("----------------------------------------------")
        print("Your Submitted Feedback:")
        print("-----------------------------------------------")
        print(feedback_entry)
    except Exception as e:
        print(f"Error saving feedback: {e}")
    press_any_key_to_go_back()
