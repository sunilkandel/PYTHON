
def add_records(emp_list):
    name=input("enter the name of the employee : ")
    emp_id=input("Enter the employee ID: ")
    salary=float(input("Enter the salary of the employee : "))
    emp_list[emp_id]={'Name':name,'Salary':salary}
    print("Record added Successfully")

def display_records(emp_list):
    print("\n Employee Record :")
    for emp_id,emp_info in emp_list.items():
        print(f"Employee ID : {emp_id}")
        for key,value in emp_info.items():
            print(f"{key}:{value}")
        print()


def calculate_bonus(emp_list):
    if not emp_list:
        print("No record to calculate bonus")




        return

def delete_records(emp_list):
    emp_id=input("Enter the employee Id to delete records:")
    if emp_id in emp_list:
        del emp_list[emp_id]
        print("Record deleted Successfully ")
    else:
        print("Employee Id not found !")


emp_list = {}

def main():
    
    while True:
        print("\n=== Age Management Menu ===")
        print("1. Add Rrcord")
        print("2. Display Record")
        print("3. Calculate Bonus")
        print("4. Delete Ages")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            add_records(emp_list)
        elif choice == '2':
            display_records(emp_list)
        elif choice == '3':
            calculate_bonus(emp_list)
        elif choice == '4':
            delete_records(emp_list)
        elif choice == '5':
            print("Thank you for using Age Management System!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()