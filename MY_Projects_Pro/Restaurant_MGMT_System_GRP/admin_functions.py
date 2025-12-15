# admin_functions.py
import os
import getpass

def admin_menu():
    while True:
        print()
        print("----------------------------------------------------")
        print("1. Create staff Account")
        print("2. Edit staff Account")
        print("3. Remove staff Account")
        print("4. Edit admin account")
        print("5. View sales")
        print("6. Customer feedback")
        print("7. Exit")
        print("--------------------------------------------------")
        
        choice = input("Please choose an option (1-7): ").strip()
        
        if choice == '1':
            create_account_by_admin()  
        elif choice == '2':
            edit_staff_account()  
        elif choice == '3':
            remove_account_by_admin()  
        elif choice == '4':
            edit_account_of_admin()
        elif choice == '5':
            view_sales_by_admin()
        elif choice == '6':
            view_feedback_by_admin()
        elif choice == '7':
            print("Exiting the program...")
            exit()
        else:
            print("Invalid choice. Please try again.")


def edit_staff_account():
    #checking if the text file exist or not
    if not os.path.exists("account_staff_admin.txt"):
        print("Error: No file found to store data.")
        return
    #opens the text file in read mode
    with open("account_staff_admin.txt", "r") as file:
        lines = file.readlines()
    
    print("Existing accounts (excluding admin):")
    for line in lines:
        stored_username, _, stored_post = line.strip().split(",")
        if stored_post != "Admin":  
            print(f"Username: {stored_username}, Post: {stored_post}")#prints in structured formate
    
    username_to_edit = input("Enter the username of the account you want to edit: ").strip()
    
    account_found = False 
    for i in range(len(lines)):
        stored_username, stored_password, stored_post = lines[i].strip().split(",")
        
        if stored_username == username_to_edit and stored_post != "Admin":  # making sure that the admin is not edited
            account_found = True
            print(f"Current account details: {stored_username}, {stored_password}, {stored_post}")
            
            while True:
                new_username = input("Enter new username (leave blank to keep current): ").strip() or stored_username
                
                # Checking if the username already exists
                username_exists = any(
                    new_username == line.strip().split(",")[0] for line in lines if line.strip().split(",")[0] != stored_username
                )
                
                if username_exists:
                    print("Error: This username already exists. Please choose a different username.")
                else:
                    break 
            
            # Get new password (only ask for confirmation if password is changed)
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
            
            # Validate new_post input
            valid_posts = ["Manager", "Chef"]
            while True:
                new_post = input("Enter new post (leave blank to keep current): ").strip() or stored_post
                
                if new_post in valid_posts:
                    break  # Exit the loop if the post is valid
                else:
                    print("Error: Invalid post. Please enter 'Manager' or 'Chef'.")
            
            # Update the line with new details
            lines[i] = f"{new_username},{new_password},{new_post}\n"
            break
    
    if account_found:
        # Write the modified lines back to the file
        with open("account_staff_admin.txt", "w") as file:
            file.writelines(lines)
        print("Account updated successfully!")
    else:
        print("Error: Account not found or cannot edit admin.")


def remove_account_by_admin(): 
    #checking if the file exist or not 
    if not os.path.exists("account_staff_admin.txt"):
        print("Error: The username and password files not found!")
        return   

    with open("account_staff_admin.txt", "r") as file:
        lines = file.readlines()
    
    # Display existing accounts excluding admin
    print("Existing accounts (excluding admin):")
    for line in lines:
        stored_username, _, stored_post = line.strip().split(",")
        if stored_post != "Admin":  # Exclude admin accounts
            print(f"Username: {stored_username}, Post: {stored_post}")
    
    # askes the admin to choose username to remove
    username_to_remove = input("Enter the username of the account you want to remove: ").strip()
    
    # check if the username exist or not
    account_found = False
    for line in lines:
        stored_username, _, stored_post = line.strip().split(",")
        if stored_username == username_to_remove and stored_post != "Admin":  # Ensure admin is not removed
            account_found = True
            # Confirmation before deletion
            confirmation = input(f"Are you sure you want to delete the account '{username_to_remove}'? (yes/no): ").strip().lower()
            if confirmation == 'yes':
                print(f"Account {username_to_remove} removed successfully!")
                continue  # Skip writing this line (removing the account)
            else:
                print("Account deletion canceled.")
                return  # Exit the function if not confirmed
    
    # Write back the other accounts
    with open("account_staff_admin.txt", "w") as file:
        for line in lines:
            if line.strip().split(",")[0] != username_to_remove:
                file.write(line)  # Write back the other accounts
    
    if not account_found:
        print("Error: Account not found or cannot remove admin.")


def create_account_by_admin():
    if not os.path.exists("account_staff_admin.txt"):
        print("Error................")
        print("No file found to store data")
        return
    else:
        print("----------------------------------------------")
        print("------------Create new roles, Admin ?----------")
        print("----------------------------------------------")
        print()
        print("<Enter 1 for Manager>")
        print("<Enter 2 for Chef>")
        while True:
            try:
                post_num = int(input("Enter the role number: "))
                if post_num == 1:
                    postname = "Manager"
                    break
                elif post_num == 2:
                    postname = "Chef"
                    break
                else:
                    print("Invalid role number. Please try again.")
            except ValueError:
                print("Invalid role input. Please choose 1 or 2 only.")
        
    
        while True:
            username = input("Enter username: ").strip()
            # Check if the username already exists
            with open("account_staff_admin.txt", "r") as file:
                existing_usernames = [line.strip().split(",")[0] for line in file]
                if username in existing_usernames:
                    print("Error: Username already exists. Please choose a different username.")
                else:
                    break  # Exit the loop if the username is unique
        
        # to check the length of password 
        while True:
            password = getpass.getpass("Enter password: ").strip()
            
            # Check password length
            if len(password) < 8:
                print("Error: Password must be at least 8 characters long.")
                continue  # goes back to enter password untill the currect length is there 
            
            # Confirm password
            confirm_password = getpass.getpass("Confirm password: ").strip()
            if password != confirm_password:
                print("Error: Passwords do not match. Please try again.")
            else:
                break  # Exit the loop if the passwords match

        post = postname # the posts are fix

        with open("account_staff_admin.txt", "a") as file:
            file.write(f"{username},{password},{post}\n")
        print("Account created successfully")



def edit_account_of_admin():
    secrect_password = "Hell_Driver@23456"
    
    # before getting to edit admin account there is a verification
    enter_secpass = getpass.getpass("Enter secret password to edit admin account: ")
    if enter_secpass != secrect_password:
        print("Error: Incorrect secret password. Access denied.")
        return

    if not os.path.exists("account_staff_admin.txt") or os.stat("account_staff_admin.txt").st_size == 0:
        print("Error: No admin account found. Please create an admin account first.")
        return

    # Asking the current informarion ro admin
    print("\n------ Edit Admin Account ------")
    username = input("Enter current admin username: ").strip()
    password = getpass.getpass("Enter current admin password: ").strip()

    updated_lines = []
    admin_found = False

    with open("account_staff_admin.txt", "r") as file:
        for line in file:
            try:
                stored_username, stored_password, stored_post = line.strip().split(",")
            except ValueError:
                print("Error: account_staff_admin.txt file is not formatted correctly.")
                return
            
            if stored_post == "Admin" and stored_username == username and stored_password == password:
                admin_found = True
                print("\nAdmin credentials verified. Proceeding with account update...\n")
                
                # New username 
                new_username = input("Enter new admin username: ").strip()
                
                # New password
                while True:
                    new_password = getpass.getpass("Enter new admin password: ").strip()

                    if len(new_password) < 8:
                        print("Error: Password must be at least 8 characters long.")
                        continue
                    
                    confirm_password = getpass.getpass("Confirm new password: ").strip()
                    if new_password != confirm_password:
                        print("Error: Passwords do not match. Please try again.")
                    else:
                        break  

                # Replacig the new informations
                updated_lines.append(f"{new_username},{new_password},Admin\n")
                print("Admin account updated successfully!")
            else:
                updated_lines.append(line)  # Keeps other accounts unchanged

    if admin_found:
        with open("account_staff_admin.txt", "w") as file:
            file.writelines(updated_lines)# writes back the updated lines
    else:
        print("Error: Incorrect admin credentials. Unable to update account.")

def view_sales_by_admin():
    # Check if the sales file exists
    if not os.path.exists("restaurant_data.txt"):
        print("Error: Sales data file not found.")
        return

    # Read sales data from the file
    with open("restaurant_data.txt", "r", encoding="utf-8") as file:
        sales_data = file.readlines()
    
    # Dictionary to store sales per month
    sales_dict = {}

    # Parse the file correctly
    current_month = None
    for line in sales_data:
        line = line.strip()
        if line.startswith("total_sales"):
            sales = int(line.split(":")[1].strip())
        elif line.startswith("month"):
            current_month = line.split(":")[1].strip()
            if current_month not in sales_dict:
                sales_dict[current_month] = []
            sales_dict[current_month].append(sales)

    while True:
        print("\nSales Report Options:")
        print("1. View total sales for all months")
        print("2. View sales for a specific month")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            print("\nTotal Sales for All Months:")
            for month, sales in sales_dict.items():
                print(f"{month}: {sum(sales)} (Entries: {sales})")

        elif choice == "2":
            month_to_view = input("Enter the month you want to view (e.g., March): ").strip().lower()
            if month_to_view in sales_dict:
                print(f"Sales for {month_to_view.capitalize()}: {sales_dict[month_to_view]} (Total: {sum(sales_dict[month_to_view])})")
            else:
                print("Error: Month not found in sales data.")

        elif choice == "3":
            print("Exiting sales view.")
            break

        else:
            print("Error: Invalid choice. Please try again.")

def view_feedback_by_admin():
    try:
        with open("feedback.txt", "r") as file:
            lines = file.readlines()
            feedback_entry = {}

            for line in lines:
                line = line.strip()
                if line.startswith("Username:"):
                    feedback_entry['username'] = line.split(": ")[1]
                elif line.startswith("Customer ID:"):
                    feedback_entry['customer_id'] = line.split(": ")[1]
                elif line.startswith("Rating:"):
                    feedback_entry['rating'] = int(line.split(": ")[1])
                elif line.startswith("Comments:"):
                    feedback_entry['comments'] = line.split(": ")[1]
                elif line == '-' * 40:  #this is how each feed back ends 
                    
                    # Displays how the feedback looks likes
                    print(f"Username: {feedback_entry['username']}")
                    print(f"Customer ID: {feedback_entry['customer_id']}")
                    print(f"Rating: {feedback_entry['rating']}")
                    print(f"Comments: {feedback_entry['comments']}")
                    print('-' * 40)  # Separates the feedback
                    feedback_entry = {}  # Reset for the next entry

            if not feedback_entry:
                print("No feedback found.")

    except FileNotFoundError:
        print("Error: Feedback file not found.")



