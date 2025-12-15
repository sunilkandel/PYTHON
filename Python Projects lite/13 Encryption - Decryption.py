import random as r
import string as s
import time as t

char = " "  +s.punctuation + s.digits + s.ascii_letters
chars = list(char)
seperator = "____________________________________________________________________"
key = chars.copy()
r.shuffle(key)

# Keys = [':', '(', '<', 'p', 'e', 'R', '|', 'h', 'T', '2', '3', 'C', 'g', 't', 'y', 'W', 'q', '6', 'u', 'd', 'm', 'a', '+', '*', '/', '7', ')', 'l', 'F', '$', 'U', '`', 'i', 'o', 'E', ' ', 'w', '&', 'V', '!', 'I', 'A', ']', 'k', '#', '~', 'z', '8', '4', 's', '^', '}', 'J', "'", '@', '\\', 'x', '=', 'L', 'v', 'r', '>', 'Z', 'Q', '[', 'j', 'B', 'b', 'O', '-', '5', 'N', 'D', '_', '1', '.', ',', 'Y', 'c', 'S', 'f', 'K', 'G', ';', 'n', '%', 'X', '?', '9', '0', '"', 'P', '{', 'H', 'M']

# print("char:",chars)
# print("Keys:", key)

is_running = True
while is_running:
    print(seperator)
    user_request = input("Enter your choice (E for Encrypt and D for decrypt) (Q to quit) : ")
    print()
    if user_request.lower() == "e":
        #Encrypt Message
        print(seperator)
        print(":::::::::::::::::::::: Message Encryption ::::::::::::::::::::::::::")
        plain_text = input("Enter your Message to Encrypt: ")
        print()
        cypher_text = ""

        for letter in plain_text:
            index = chars.index(letter)
            cypher_text += key[index]
            
        print(f"Original Message  : {plain_text}")
        print(f"Encrypted Message : {cypher_text}")


    elif user_request.lower() == "d":
        #Decrypt Message
        print(seperator)
        print(":::::::::::::::::::::: Message Decryption ::::::::::::::::::::::::::")
        cypher_text = input("Enter your Encrypted Message to Decrypt: ")
        print()
        plain_text = ""

        for letter in cypher_text:
            index = key.index(letter)
            plain_text += chars[index]
            
        print(f"Encrypted Message            : {cypher_text}")
        print(f"Original (Decrypted) Message : {plain_text}")
        
    elif user_request.lower() == "q":
        print("quitting...................................")
        t.sleep(2)
        is_running = False
        
        
    else:
        print(seperator)
        print("Please Enter a Valid Choice! (E or D)")
