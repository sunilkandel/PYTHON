def create_account(username, password):
    file=open("fff.txt","a")
    file.write(username + ":" + password+ "\n")
    print("Account created successfully.")
def login(username, password):
    file=open("fff.txt", "r")
    for line in file:
        stored_username, stored_password = line.strip().split(":")
        if username == stored_username and password == stored_password:
            return True
    return False

while True:
    print(" \n1. Create Account ")
    print("2. Login")
    print("3. Exit")
    choice = input("Enter Your choice: ")
    
    if choice == "1":
        username= input("Enter username: ")
        password= input("Enter Password: ")
        create_account(username, password)
    
    elif choice =="2":
        username= input("Enter username: ")
        password= input("Enter Password: ")
        if login(username, password):
            print(f"Welcome {username}")
        else:
            print("Invalid username or password.")
    
    elif choice== "3":
        print("Exiting Program.")
        break
    else :
        print ("Invalid choice. Please try again.")