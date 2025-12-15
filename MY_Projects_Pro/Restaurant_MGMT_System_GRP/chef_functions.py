import os
import getpass
from datetime import datetime
def chef_menu():
    while True:
        print("\nChef Menu:")
        print("1. View Orders ")
        print("2. Update Order Status")
        print("3. Request Ingredients")
        print("4. Update Profile")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            chef_view_orders()
        elif choice == '2':
            update_order_status()
        elif choice == '3':
            request_ingredient()
        elif choice == '4':
            update_profile()
        elif choice == '5':
           exit()
        else:
            print("Invalid choice. Please try again.")
            print("********************************************************")

def chef_view_orders():       #Allow chefs to view all orders.
    if not os.path.exists(ORDERS_FILE):
        print("No orders found!")
        return
    
    with open(ORDERS_FILE, 'r') as file:
        orders = file.readlines()
    
    print("\n========= Pending Orders =========")
    for line in orders:
        print(line.strip())
    print("=================================")



ORDERS_FILE = "orders.txt"
# View orders and update status
def update_order_status():
    """View orders from a file and update their status."""
    if not os.path.exists(ORDERS_FILE):
        print("No orders found!")
        return
    
    with open(ORDERS_FILE, 'r') as file:
        lines = file.readlines()
    
    updated_lines = []
    inside_order = False
    user_order_found = False
    
    for i in range(len(lines)):
        line = lines[i].strip()
        
        if line.startswith("Username:"):
            print(f"{line}")
            inside_order = True
            user_order_found = True
        
        if inside_order and line.startswith("Status:"):
            print(f"Current {line}")
            new_status = input("Enter new status (Pending/In Progress/Completed): ").strip()
            if new_status in ["Pending", "In Progress", "Completed"]:
                lines[i] = f"Status: {new_status}\n"
            inside_order = False  # End processing after updating status
        
        updated_lines.append(lines[i])
    
    if user_order_found:
        with open(ORDERS_FILE, 'w') as file:
            file.writelines(updated_lines)
        print("Order status updated successfully!")
    else:
        print("No orders found.")




# Function to request ingredients
def request_ingredient():
    print("Choose an action:")
    print("1. Add Ingredient")
    print("2. Edit Ingredient")
    print("3. Delete Ingredient")
    action = input("Enter your choice (1, 2, or 3): ").strip()
    
    try:
        with open("ingredients.txt", 'r') as file:
            ingredients = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("Error: ingredients.txt not found!")
        return

    if action == '1':
        ingredient = input("Enter ingredient and quantity to add: ")
        ingredients.append(ingredient)
        with open("ingredients.txt", 'w') as file:
            for ing in ingredients:
                file.write(f"{ing}\n")
        print(f"Ingredient - {ingredient} added.")
        print("********************************************************")
    elif action == '2':
        ingredient = input("Enter ingredient to edit: ")
        for ing in ingredients:
            if ing == ingredient:
                new_ingredient = input("Enter new ingredient name: ")
                ingredients[ingredients.index(ingredient)] = new_ingredient
                with open("ingredients.txt", 'w') as file:
                    for ing in ingredients:
                        file.write(f"{ing}\n")
                print(f"Ingredient - {ingredient} updated to {new_ingredient}.")
                print("********************************************************")
                return
        print("Ingredient not found.")
    elif action == '3':
        ingredient = input("Enter ingredient to delete: ")
        if ingredient in ingredients:
            ingredients.remove(ingredient)
            with open("ingredients.txt", 'w') as file:
                for ing in ingredients:
                    file.write(f"{ing}\n")
            print(f"Ingredient - {ingredient} deleted.")
            print("********************************************************")
        else:
            print("Ingredient not found.")
            print("********************************************************")
    else:
        print("Invalid action.")
        print("********************************************************")

def update_profile():
     # Prompt for the chef's username
    username = input("Enter your username to verify your identity: ").strip()

    # Check if the chef's profile file exists
    if not os.path.exists("account_staff_admin.txt"):
        print("Error: Account file not found!")
        return

    # Read the existing accounts
    with open("account_staff_admin.txt", "r") as file:
        lines = file.readlines()

    updated_lines = []
    chef_found = False

    for line in lines:
        try:
            stored_username, stored_password, stored_post = line.strip().split(",")
        except ValueError:
            print("Error: account file is not formatted correctly.")
            return

        if stored_post == "Chef" and stored_username == username:
            chef_found = True
            print("\nChef credentials verified. Proceeding with account update...\n")

            # New username
            new_username = input("Enter new username (leave blank to keep current): ").strip() or stored_username

            # Check if the new username already exists
            username_exists = any(
                new_username == line.strip().split(",")[0] for line in lines if line.strip().split(",")[0] != stored_username
            )

            if username_exists:
                print("Error: This username already exists. Please choose a different username.")
                return

            # New password
            new_password = getpass.getpass("Enter new password (leave blank to keep current): ").strip()
            if new_password:  # Only if user enters a new password
                while len(new_password) < 8:
                    print("Error: Password must be at least 8 characters long.")
                    new_password = getpass.getpass("Enter new password again: ").strip()

                confirm_new_password = getpass.getpass("Confirm new password: ").strip()
                if new_password != confirm_new_password:
                    print("Error: Passwords do not match. Please try again.")
                    return
            else:
                new_password = stored_password  # Keep old password if blank

            # Update the line with new details
            updated_lines.append(f"{new_username},{new_password},Chef\n")
            print("Profile updated successfully!")
        else:
            updated_lines.append(line)  # Keep other accounts unchanged

    if chef_found:
        # Write the updated lines back to the file
        with open("account_staff_admin.txt", "w") as file:
            file.writelines(updated_lines)
    else:
        print("Error: Chef account not found.")


