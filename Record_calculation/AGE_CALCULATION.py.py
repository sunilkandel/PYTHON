def add_age(age_list):
    while True:
        try:
            num_ages = int(input("How many ages would you like to add? "))
            if num_ages <= 0:
                print("Please enter a positive number")
                return
            
            for i in range(num_ages):
                while True:
                    try:
                        age = float(input(f"Enter age {i+1}: "))
                        if age < 0:
                            print("Age cannot be negative. Please try again.")
                            continue
                        age_list.append(age)
                        print(f"Age {age} added successfully")
                        break
                    except ValueError:
                        print("Please enter a valid number")
        except ValueError:
            print("Please enter a valid number for the count of ages")

def display_ages(age_list):
    if not age_list:
        print("No ages in the list")
        return
    print("\nCurrent ages in list:")
    for i, age in enumerate(age_list, 1):
        print(f"{i}. {age}")

def calculate_statistics(age_list):
    if not age_list:
        print("No ages to calculate statistics")
        return
    
    avg_age = sum(age_list) / len(age_list)
    max_age = max(age_list)
    min_age = min(age_list)
    
    print("\nAge Statistics:")
    print(f"Average Age: {avg_age:.2f}")
    print(f"Maximum Age: {max_age}")
    print(f"Minimum Age: {min_age}")
    print(f"Total number of ages: {len(age_list)}")

def delete_age(age_list):
    if not age_list:
        print("No ages to delete")
        return
    
    display_ages(age_list)
    while True:
        try:
            index = int(input("Enter the number of the age to delete: ")) - 1
            if 0 <= index < len(age_list):
                deleted_age = age_list.pop(index)
                print(f"Age {deleted_age} deleted successfully")
            else:
                print("Invalid index")
        except ValueError:
            print("Please enter a valid number")

def main():
    age_list = []
    while True:
        print("\n=== Age Management Menu ===")
        print("1. Add Ages")
        print("2. Display Ages")
        print("3. Calculate Statistics")
        print("4. Delete Age")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            add_age(age_list)
        elif choice == '2':
            display_ages(age_list)
        elif choice == '3':
            calculate_statistics(age_list)
        elif choice == '4':
            delete_age(age_list)
        elif choice == '5':
            print("Thank you for using Age Management System!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()