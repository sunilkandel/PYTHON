import os
from random import randint

pas = input("Send the password: ")

keys = ["1","2","3","4","5","6","7","8","9","0","a","q","w","e","r","t","y","u","i","o","p","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]

pwg=""
while(pwg!=pas):
    pwg=""
    for i in range(len(pas)):
        gesspass = keys[randint(0,4)]
        pwg = str(gesspass)+ str(pwg)
        print(pwg)
        print("attacking......please wait")
        os.system("cls")
        
        
print(f"The Pass is: {pwg}")
