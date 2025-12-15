# login_signup.py
import os
import time
import getpass
from admin_functions import admin_menu
from manager_functions import main
from chef_functions import chef_menu
from CUSTOMERS_FUNCTION import load_users, login_cus,customer_registration
from restaurant_info import restaurant_info

def main_menu():
    print("--------------------------------------------------")
    print("--------------- Welcome to the Restaurant --------")       
    print("--------------------------------------------------")
    while True:
        print("1. Login")
        print("2. New Customer Registration")
        print("3. Restaurant Information")
        print("4. Exit")
        print("--------------------------------------------------")
        
        choice = input("Please choose an option (1-4): ").strip()
        
        if choice == '1':
            login()  
        elif choice == '2':
            customer_registration()
        elif choice == '3':
            restaurant_info() 
        elif choice == '4':
            print("Exiting the program...")
            exit()  
        else:
            print("Invalid choice. Please try again.")
            print("----------------------------------")

def login():
    print("--------------------------------------------------")
    print("--------------- Login Options --------------------")
    print("1. Admin")
    print("2. Chef")
    print("3. Customer")
    print("4. Manager")
    print("5. Exit")
    print("--------------------------------------------------")
    while True:
        role_choice = input("Please choose your role (1-4): ").strip()
        if role_choice == '1':
            login_or_signup()      
        elif role_choice == '2':
            login_chef()  
        elif role_choice == '3':
            load_users()
            login_cus()  
        elif role_choice == '4':
            main()  
        elif role_choice == '5':
            return
        else:
            print("Invalid choice. Please try again.")
            
def login_or_signup():
            while True:
                siglog=input("Enter 1 to login or 2 to signup for the first time::")
                if siglog =='1':
                    login_admin()  # Call the admin login function
                elif siglog =='2':
                    create_account_for_admin()
                else:
                    print("Wrong input. Please input 1 or 2")
                    

def login_admin():
    print("------------------------------")
    print("--------Welcome Admin---------")
    print("------------------------------")
    attempts = 3
    wait_time = 1
    current_wait_cycle = 0
    max_wait_cycle = 3
    if not os.path.exists("account_staff_admin.txt"):
        print("No admin account found. Please create an admin account.\n")
        create_account_for_admin()
        return
    
    while attempts > 0:
        username = input("Enter username: ").strip()
        
        while True:
            password = getpass.getpass("Enter password: ").strip()
            if len(password) < 8:
                print("Error: Password must be at least 8 characters long.")
            else:
                break  

        post = "Admin" 

        with open("account_staff_admin.txt", "r") as file:
            login_success = False
            for line in file:
                try:
                    stored_username, stored_password, stored_post = line.strip().split(",")
                except ValueError:
                    print("Error: account file is not formatted correctly.") 
                    continue   
                if stored_username == username and stored_password == password and stored_post == post:
                    print("\nLogin successful! welcome admin")
                    login_success = True
                    break
            if login_success:
                admin_menu()
                return
                
        attempts -= 1    
        print(f"Invalid credentials. {attempts} attempts remaining.")
        if attempts == 0:
            current_wait_cycle += 1
            if current_wait_cycle > max_wait_cycle:
                print("Too many failed attempts and cycle The program is now locked.")
                exit() 
            
            print(f"Too many failed attempts. Please wait for {wait_time} seconds")
            time.sleep(wait_time)
            attempts = 3
            wait_time *= 2
            print("You can now try to login again.")


def create_account_for_admin():
    secrect_password = "Hell_Driver@23456"
    enter_secpass = getpass.getpass("Enter secrect password to create admin:::::::")
    if enter_secpass == secrect_password:
        print("------------------------------------------")
        print("---------First time login, Admin ?--------")
        print("------------------------------------------")
        if not os.path.exists("account_staff_admin.txt"):
            with open("account_staff_admin.txt", "w") as file:
                pass
        if os.stat("account_staff_admin.txt").st_size == 0:   
            print("Procedding to create the first account(admin)..............") 
            username = input("Enter username for admin: ").strip()
            
            # Loop until a valid password is entered
            while True:
                password = getpass.getpass("Enter password for admin: ").strip()
                
                # Check password length
                if len(password) < 8:
                    print("Error: Password must be at least 8 characters long.")
                    continue  # Prompt for password again
                
                # Confirm password
                confirm_password = getpass.getpass("Confirm password for admin: ").strip()
                if password != confirm_password:
                    print("Error: Passwords do not match. Please try again.")
                else:
                    break  # Exit the loop if the passwords match

            post = "Admin"  # fixed post for admin

            with open("account_staff_admin.txt", "a") as file:
                file.write(f"{username},{password},{post}\n")
            print("First account(admin) created successfully!")
            login_admin()
        else:
            admin_exists = False
            with open("account_staff_admin.txt", "r") as file:
                for line in file:
                    try:
                        _, _, stored_post = line.strip().split(",")
                    except ValueError:
                        print("Error: account.txt file is not formatted correctly.")
                        return
                    if stored_post == "Admin":
                        admin_exists = True
                        break

            if admin_exists:
                print("Admin account already exists. Please login.\n")
                login_admin() 
            else:
                print("Admin account not found. Please create an admin account...............\n")  
                username = input("Enter username for admin: ").strip()
                
                
                while True:
                    password = getpass.getpass("Enter password for admin: ").strip()
                    

                    if len(password) < 8:
                        print("Error: Password must be at least 8 characters long.")
                        continue  
                    
                    confirm_password = getpass.getpass("Confirm password for admin: ").strip()
                    if password != confirm_password:
                        print("Error: Passwords do not match. Please try again.")
                    else:
                        break  
                post = "Admin"  
                with open("account_staff_admin.txt", "a") as file:
                    file.write(f"{username},{password},{post}\n")
                print("Admin account created successfully!")
                login_admin()
    else:
        print("locked.....................................")
        exit()  


#chefs login function

def login_chef():
    attempts = 3  # Maximum login attempts
    attempt_time = 30  # Wait time after failed attempts

    while attempts > 0:
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ").strip()  # Mask password input
        post = "Chef"  # Fixed role

        # Validate input
        if not username or not password:
            print("Username and password cannot be empty. Please try again.")
            print("********************************************************")
            continue

        # Open the file containing account details
        try:
            with open("account_staff_admin.txt", "r") as file:
                for line in file:
                    # Ensure correct format
                    if line.strip():
                        try:
                            stored_username, stored_password, stored_post = line.strip().split(",")
                        except ValueError:
                            print("Error: Incorrect file format in line:", line.strip())
                            continue  # Skip badly formatted lines

                        # Check if the credentials match (case-insensitive username)
                        if (stored_username.lower() == username.lower() and 
                            stored_password == password and 
                            stored_post == post):
                            print(f"Login Successful. Welcome, {username}!")
                            print("********************************************************")
                            chef_menu()  # Call the menu function
                            return  # Exit the function immediately

        except FileNotFoundError:
            print("Error: Account file not found!")
            return False

        # Decrease attempts if credentials are invalid
        attempts -= 1
        print(f"Invalid credentials. {attempts} attempt(s) remaining.")

        if attempts == 0:
            print("Too many invalid attempts. Please wait for 30 seconds before trying again.")
            print("********************************************************")
            time.sleep(attempt_time)  # Pause before resetting attempts
            attempts = 3  # Reset attempts for a new login cycle

    return False  # Return False if the user couldn't log in successfully




