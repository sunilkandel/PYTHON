import json
import datetime

# File to store job applications
FILE_NAME = "job_applications.json"

def load_applications():
    """Load applications from a JSON file."""
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_applications(applications):
    """Save applications to a JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(applications, file, indent=4)

def add_application():
    """Add a new job application."""
    company = input("Enter company name: ")
    position = input("Enter position: ")
    status = input("Enter application status (Applied/Interviewed/Rejected/Accepted): ")
    date_applied = datetime.date.today().strftime("%Y-%m-%d")
    
    application = {
        "Company": company,
        "Position": position,
        "Status": status,
        "Date Applied": date_applied
    }
    
    applications = load_applications()
    applications.append(application)
    save_applications(applications)
    print("Application added successfully!")

def view_applications():
    """View all job applications."""
    applications = load_applications()
    if not applications:
        print("No job applications found.")
        return
    
    for index, app in enumerate(applications, start=1):
        print(f"{index}. {app['Company']} - {app['Position']} ({app['Status']}) - Applied on {app['Date Applied']}")

def main():
    while True:
        print("\nJob Application Tracker")
        print("1. Add a Job Application")
        print("2. View Applications")
        print("3. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_application()
        elif choice == "2":
            view_applications()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
