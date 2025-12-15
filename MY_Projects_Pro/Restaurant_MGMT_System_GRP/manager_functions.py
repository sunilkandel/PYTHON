# Global variables
accounts = {}
menu = {}
total_sales = 0
month = ""
customers = {}

def load_data():
    global total_sales, month
    try:
        with open('restaurant_data.txt', 'r') as file:
            for line in file:
                if line.startswith("total_sales:"):
                    total_sales = int(line.split(":")[1].strip())
                elif line.startswith("month:"):
                    month = line.split(":")[1].strip()
            print("Restaurant data loaded successfully.")
    except FileNotFoundError:
        print("No previous restaurant data found. Starting fresh.")
    except Exception as e:
        print(f"Error loading restaurant data: {e}")

def save_data():
    with open('restaurant_data.txt', 'a') as file:
        file.write(f"total_sales:{total_sales}\n")
        file.write(f"month:{month}\n")
    print("Restaurant data saved successfully.")

def load_accounts():
    global accounts
    try:
        with open('account_staff_admin.txt', 'r') as file:
            for line in file:
                username, password, _ = line.strip().split(",")
                accounts[username] = password
            print("Account data loaded successfully.")
    except FileNotFoundError:
        print("No previous account data found. Starting fresh.")
    except Exception as e:
        print(f"Error loading account data: {e}")

def load_menu():
    global menu
    try:
        with open('menu.txt', 'r') as file:
            for line in file:
                item_number, item_name, item_price = line.strip().split(",")
                menu[int(item_number)] = (item_name, int(float(item_price)))
            print("Menu data loaded successfully.")
    except FileNotFoundError:
        print("No previous menu data found. Starting with a default menu.")
        menu = default_menu()
        save_menu()

def default_menu():
    return {
        1: ("Cheeseburger", 10),
        2: ("Chicken Sandwich", 8),
        3: ("French Fries", 5),
        4: ("Onion Rings", 6),
        5: ("Hot Dog", 4),
        6: ("Fish Sandwich", 9),
        7: ("Chicken Nuggets", 7),
        8: ("Veggie Burger", 10),
        9: ("Taco", 3),
        10: ("Pizza Slice", 2),
        11: ("Caesar Salad", 7),
        12: ("Milkshake", 5),
        13: ("Soft Drink", 2),
        14: ("Iced Tea", 3),
        15: ("Mozzarella Sticks", 6),
        16: ("Buffalo Wings", 8),
        17: ("Quesadilla", 7),
        18: ("Chili Cheese Fries", 5),
        19: ("Poutine", 8),
        20: ("Apple Pie", 4)
    }

def load_customers():
    global customers
    try:
        with open('customer.txt', 'r') as file:
            for line in file:
                name, order_numbers, month = line.strip().split(",")
                customers[name] = {
                    "order_numbers": order_numbers.split(";"),
                    "month": month
                }
            print("Customer data loaded successfully.")
    except FileNotFoundError:
        print("No previous customer data found. Starting fresh.")
    except Exception as e:
        print(f"Error loading customer data: {e}")

def save_customers():
    with open('customer.txt', 'w') as file:
        for name, details in customers.items():
            order_numbers = ";".join(details["order_numbers"])
            file.write(f"{name},{order_numbers},{details['month']}\n")
    print("Customer data saved successfully.")

def save_menu():
    with open('menu.txt', 'w') as file:
        for number in sorted(menu.keys()):
            item_name, item_price = menu[number]
            file.write(f"{number},{item_name},{item_price}\n")
    print("Menu data saved successfully.")

def create_account(username, password):
    if username in accounts:
        print("Account already exists.")
    else:
        accounts[username] = password
        save_account_to_file(username, password)
        print("Account created successfully.")

def save_account_to_file(username, password):
    with open('account_staff_admin.txt', 'a') as file:
        file.write(f"{username},{password},manager\n")

def login(username, password):
    if username in accounts and accounts[username] == password:
        print("Login successful.")
        return True
    else:
        print("Invalid username or password.")
        return False

def remove_account(username):
    if username in accounts:
        del accounts[username]
        save_all_accounts()
        print("Account removed successfully.")
    else:
        print("Account does not exist.")

def save_all_accounts():
    with open('account_staff_admin.txt', 'w') as file:
        for username, password in accounts.items():
            file.write(f"{username},{password},manager\n")

def display_menu():
    print("\nMenu:")
    for number in sorted(menu.keys()):
        item_name, item_price = menu[number]
        print(f"{number}. {item_name}: ${item_price}")
    print()

def display_ingredients():
    try:
        with open('ingredients.txt', 'r') as file:
            print("\nIngredients:")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No ingredients file found.")

def take_order():
    global total_sales, month
    order_summary = []
    order_total = 0
    order_count = int(input("How many items would you like to order? "))
    for _ in range(order_count):
        try:
            item_number = int(input("Enter the item number: "))
            if item_number in menu:
                item_name, item_price = menu[item_number]
                order_summary.append((item_name, item_price))
                order_total += item_price
                print(f"{item_name} added to your order.")
            else:
                print(f"Item number {item_number} is not on the menu.")
        except ValueError:
            print("Please enter a valid number.")

    print("\nOrder Summary:")
    for item_name, item_price in order_summary:
        print(f"{item_name}: ${item_price}")
    print(f"Total: ${order_total}")

    total_sales += order_total
    print(f"Updated Total Sales: ${total_sales}")

    month = input("What month is it? (e.g., January, February, etc.): ")
    print(f"Month set to: {month}")

def show_total_sales():
    print(f"Total sales amount: ${total_sales}")

def add_menu_item(item_number, item_name, item_price):
    if item_number in menu:
        print("Item number already exists. Use update_menu_item to change it.")
    else:
        menu[item_number] = (item_name, int(item_price))
        save_menu()
        print("Menu item added successfully.")

def update_menu_item(item_number, item_name, item_price):
    if item_number in menu:
        menu[item_number] = (item_name, int(item_price))
        save_menu()
        print("Menu item updated successfully.")
    else:
        print("Item number does not exist. Use add_menu_item to add it.")

def remove_menu_item(item_number):
    if item_number in menu:
        del menu[item_number]
        save_menu()
        print("Menu item removed successfully.")

def create_customer(name, order_numbers, month):
    if name in customers:
        print("Customer already exists.")
    else:
        customers[name] = {
            "order_numbers": order_numbers.split(";"),
            "month": month
        }
        save_customers()
        print("Customer created successfully.")

def edit_customer(name, order_numbers, month):
    if name in customers:
        customers[name] = {
            "order_numbers": order_numbers.split(";"),
            "month": month
        }
        save_customers()
        print("Customer details updated successfully.")
    else:
        print("Customer does not exist.")

def remove_customer(name):
    if name in customers:
        del customers[name]
        save_customers()
        print("Customer removed successfully.")
    else:
        print("Customer does not exist.")

def display_customers():
    if not customers:
        print("No customers found.")
        return
    
    print("\nCustomer Details:")
    for name, details in customers.items():
        order_numbers = ", ".join(details["order_numbers"])
        month = details["month"]
        print(f"Name: {name}, Month: {month}, Order Numbers: {order_numbers}")
    print()

def main():
    global total_sales, month
    load_data()
    load_accounts()
    load_menu()
    load_customers()

    while True:
        print("\n1. Create Account")
        print("2. Login")
        print("3. Remove Account")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            username = input("Enter username: ")
            password = input("Enter password: ")
            create_account(username, password)

        elif choice == '2':
            attempts = 0  # Initialize the attempt counter
            while attempts < 3:  # Allow up to 3 attempts
                username = input("Enter username: ")
                password = input("Enter password: ")
                if login(username, password):
                    while True:
                        print("\n1. Display Menu")
                        print("2. Display Ingredients")
                        print("3. Take Order")
                        print("4. Show Total Sales")
                        print("5. Manage Customers")
                        print("6. Modify Menu")
                        print("7. Logout")
                        option = input("Choose an option: ")

                        if option == '1':
                            display_menu()
                        elif option == '2':
                            display_ingredients()
                        elif option == '3':
                            take_order()
                        elif option == '4':
                            show_total_sales()
                        elif option == '5':
                            while True:
                                print("\n1. Create Customer")
                                print("2. Edit Customer Details")
                                print("3. Remove Customer")
                                print("4. Display Customer Details")
                                print("5. Back to previous screen")
                                customer_option = input("Choose an option: ")

                                if customer_option == '1':
                                    name = input("Enter customer name: ")
                                    order_numbers = input("Enter order numbers (separated by semicolons): ")
                                    month = input("Enter month: ")
                                    create_customer(name, order_numbers, month)

                                elif customer_option == '2':
                                    name = input("Enter customer name to edit: ")
                                    order_numbers = input("Enter new order numbers (separated by semicolons): ")
                                    month = input("Enter new month: ")
                                    edit_customer(name, order_numbers, month)

                                elif customer_option == '3':
                                    name = input("Enter customer name to remove: ")
                                    remove_customer(name)

                                elif customer_option == '4':
                                    display_customers()

                                elif customer_option == '5':
                                    break

                                else:
                                    print("Invalid option.")

                        elif option == '6':
                            while True:
                                print("\n1. Add Menu Item")
                                print("2. Update Menu Item")
                                print("3. Remove Menu Item")
                                print("4. Back to previous screen ")
                                menu_option = input("Choose an option: ")

                                if menu_option == '1':
                                    item_number = int(input("Enter item number: "))
                                    item_name = input("Enter item name: ")
                                    item_price = int(input("Enter item price: "))
                                    add_menu_item(item_number, item_name, item_price)

                                elif menu_option == '2':
                                    item_number = int(input("Enter item number to update: "))
                                    item_name = input("Enter new item name: ")
                                    item_price = int(input("Enter new item price: "))
                                    update_menu_item(item_number, item_name, item_price)

                                elif menu_option == '3':
                                    item_number = int(input("Enter item number to remove: "))
                                    remove_menu_item(item_number)

                                elif menu_option == '4':
                                    break

                                else:
                                    print("Invalid option.")

                        elif option == '7':
                            print("Logging out...")
                            break
                        else:
                            print("Invalid option.")
                    break  # Exit the login loop after successful login
                else:
                    attempts += 1  # Increment the attempt counter
                    if attempts < 3:
                        print(f"You have {3 - attempts} attempts left.")
                    else:
                        print("Too many failed attempts. Please try again later.")

        elif choice == '3':
            username = input("Enter username to remove: ")
            remove_account(username)

        elif choice == '4':
            save_data()
            print("Exiting...")
            exit()

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()