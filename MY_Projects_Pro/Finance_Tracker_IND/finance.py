import json
import datetime
import matplotlib.pyplot as plt
from collections import defaultdict


FILE_NAME = "finance_data.json"

class FinanceManager:
    def __init__(self):
        self.data = self.load_data()

    def load_data(self):
        """Load financial data from a JSON file."""
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"income": [], "expenses": []}

    def save_data(self):
        """Save financial data to a JSON file."""
        with open(FILE_NAME, "w") as file:
            json.dump(self.data, file, indent=4)

    def add_record(self, record_type, amount, category, description):
        """Add a new income or expense record."""
        if record_type not in ["income", "expenses"]:
            raise ValueError("Invalid record type. Must be 'income' or 'expenses'.")
        
        record = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.data[record_type].append(record)
        self.save_data()
        print(f"{record_type.capitalize()} record added successfully!")

    def view_records(self, record_type):
        """View income or expense records."""
        if record_type not in ["income", "expenses"]:
            raise ValueError("Invalid record type. Must be 'income' or 'expenses'.")
        
        if not self.data[record_type]:
            print(f"No {record_type} records found.")
            return
        
        for index, record in enumerate(self.data[record_type], start=1):
            print(f"{index}. {record['category']} - {record['amount']} ({record['description']}) - Date: {record['date']}")

    def generate_report(self, year=None, month=None):
        """Generate a report based on a specific year and month."""
        income_total = 0
        expenses_total = 0
        
        for record in self.data["income"]:
            record_date = datetime.datetime.strptime(record["date"], "%Y-%m-%d %H:%M:%S")
            if (year and record_date.year != year) or (month and record_date.month != month):
                continue
            income_total += record["amount"]
        
        for record in self.data["expenses"]:
            record_date = datetime.datetime.strptime(record["date"], "%Y-%m-%d %H:%M:%S")
            if (year and record_date.year != year) or (month and record_date.month != month):
                continue
            expenses_total += record["amount"]
        
        print(f"\n{'='*40}")
        print(f"Report for {'Year ' + str(year) if year else 'Month ' + str(month)}:")
        print(f"Total Income: {income_total}")
        print(f"Total Expenses: {expenses_total}")
        print(f"Balance: {income_total - expenses_total}")
        print(f"{'='*40}\n")

    def visualize_data(self):
        """Generate a pie chart of income vs expenses."""
        income_total = sum([record['amount'] for record in self.data['income']])
        expenses_total = sum([record['amount'] for record in self.data['expenses']])

        categories = ['Income', 'Expenses']
        values = [income_total, expenses_total]

        plt.pie(values, labels=categories, autopct='%1.1f%%', startangle=90, colors=['#4CAF50', '#FF5722'])
        plt.title('Income vs Expenses')
        plt.axis('equal')
        plt.show()


def main():
    manager = FinanceManager()

    while True:
        print("\nPersonal Finance Management System")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Income Records")
        print("4. View Expense Records")
        print("5. Generate Report")
        print("6. Visualize Data")
        print("7. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter income amount: "))
            category = input("Enter income category (e.g., Salary, Bonus): ")
            description = input("Enter description: ")
            manager.add_record("income", amount, category, description)

        elif choice == "2":
            amount = float(input("Enter expense amount: "))
            category = input("Enter expense category (e.g., Rent, Groceries): ")
            description = input("Enter description: ")
            manager.add_record("expenses", amount, category, description)

        elif choice == "3":
            manager.view_records("income")

        elif choice == "4":
            manager.view_records("expenses")

        elif choice == "5":
            year = input("Enter year (optional): ")
            month = input("Enter month (optional): ")

            year = int(year) if year else None
            month = int(month) if month else None
            manager.generate_report(year, month)

        elif choice == "6":
            manager.visualize_data()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
