import os
from random import choice
import string

# Full character set including letters, digits, and symbols
keys = list(string.ascii_letters + string.digits + string.punctuation)

# Get password input
pas = input("Enter the password to guess: ")

pwg = ""
attempts = 0

while pwg != pas:
    pwg = ""
    for _ in range(len(pas)):
        pwg += choice(keys)
    
    attempts += 1
    print(f"{pwg}")
    print("Guessing... please wait")
    os.system("cls")  # Commented out to avoid hiding output

print(f"\nPassword guessed successfully after {attempts} attempts!")
print(f"The password is: {pwg}")
