# restaurant_info.py
def restaurant_info():
    with open("restaurant_info.txt", "r", encoding="utf-8") as file:
        print(file.read())
    input("\nPress any key to go back to the main menu...")  # Wait for user input before returning