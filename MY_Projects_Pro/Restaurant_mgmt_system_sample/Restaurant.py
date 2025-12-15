import os

# Define the file paths for storing data
USER_FILE = 'users.txt'
MENU_FILE = 'menu.txt'
ORDERS_FILE = 'orders.txt'
FEEDBACK_FILE = 'feedback.txt'
RESERVATIONS_FILE = 'reservations.txt'

# Function to load data from a file
def load_data(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            return [line.strip() for line in file.readlines()]
    return []

# Function to save data to a file
def save_data(file_path, data):
    with open(file_path, 'w') as file:
        for item in data:
            file.write(f"{item}\n")

# Function to authenticate user
def authenticate_user(username, password):
    users = load_data(USER_FILE)
    for user in users:
        user_data = user.split(',')
        if user_data[0] == username and user_data[1] == password:
            return user_data[2]  # Return the role of the user
    return None

# Function to register a new user
def register_user(username, password, role):
    users = load_data(USER_FILE)
    users.append(f"{username},{password},{role}")
    save_data(USER_FILE, users)

# Function to display menu options based on user role
def display_menu(role):
    if role == 'Admin':
        print("1. Manage Staff")
        print("2. View Sales Report")
        print("3. View Feedback")
        print("4. Update Profile")
    elif role == 'Manager':
        print("1. Manage Customers")
        print("2. Manage Menu")
        print("3. View Ingredients List")
        print("4. Update Profile")
    elif role == 'Chef':
        print("1. View Orders")
        print("2. Update Order Status")
        print("3. Request Ingredients")
        print("4. Update Profile")
    elif role == 'Customer':
        print("1. View & Order Food")
        print("2. View Order Status")
        print("3. Send Feedback")
        print("4. Make a Reservation")
        print("5. Update Profile")

# Function to manage staff (Admin)
def manage_staff():
    print("Managing staff...")

# Function to view sales report (Admin)
def view_sales_report():
    print("Viewing sales report...")

# Function to view feedback (Admin)
def view_feedback():
    feedbacks = load_data(FEEDBACK_FILE)
    for feedback in feedbacks:
        print(feedback)

# Function to update profile
def update_profile(username):
    print(f"Updating profile for {username}...")

# Function to manage customers (Manager)
def manage_customers():
    print("Managing customers...")

# Function to manage menu (Manager)
def manage_menu():
    menu = load_data(MENU_FILE)
    for item in menu:
        print(item)

# Function to view ingredients list (Manager)
def view_ingredients_list():
    print("Viewing ingredients list...")

# Function to view orders (Chef)
def view_orders():
    orders = load_data(ORDERS_FILE)
    for order in orders:
        print(order)

# Function to update order status (Chef)
def update_order_status():
    print("Updating order status...")

# Function to request ingredients (Chef)
def request_ingredients():
    print("Requesting ingredients...")

# Function to view and order food (Customer)
def view_and_order_food(username):
    menu = load_data(MENU_FILE)
    for item in menu:
        print(item)
    
    order = input("Enter your order: ")
    orders = load_data(ORDERS_FILE)
    orders.append(f"{username},{order}")
    save_data(ORDERS_FILE, orders)

# Function to view order status (Customer)
def view_order_status(username):
    orders = load_data(ORDERS_FILE)
    for order in orders:
        order_data = order.split(',')
        if order_data[0] == username:
            print(order)

# Function to send feedback (Customer)
def send_feedback(username):
    feedback = input("Enter your feedback: ")
    feedbacks = load_data(FEEDBACK_FILE)
    feedbacks.append(f"{username},{feedback}")
    save_data(FEEDBACK_FILE, feedbacks)

# Function to make a reservation (Customer)
def make_reservation(username):
    date = input("Enter reservation date (YYYY-MM-DD): ")
    time = input("Enter reservation time (HH:MM): ")
    num_people = input("Enter number of people: ")
    
    reservations = load_data(RESERVATIONS_FILE)
    reservations.append(f"{username},{date},{time},{num_people}")
    save_data(RESERVATIONS_FILE, reservations)
    print("Reservation made successfully!")

# Main function
def main():
    # Register some users for testing
    register_user('admin', 'admin123', 'Admin')
    register_user('manager', 'manager123', 'Manager')
    register_user('chef', 'chef123', 'Chef')
    register_user('customer', 'customer123', 'Customer')

    # Login process
    attempts = 0
    while attempts < 3:
        username = input("Enter username: ")
        password = input("Enter password: ")
        
        role = authenticate_user(username, password)
        
        if role:
            print(f"Welcome {username}! You are logged in as {role}.")
            display_menu(role)
            if role == 'Customer':
                choice = input("Enter your choice: ")
                if choice == '4':
                    make_reservation(username)
            break
        else:
            attempts += 1
            print(f"Invalid credentials. Attempt {attempts}/3.")
    
if __name__ == "__main__":
    main()