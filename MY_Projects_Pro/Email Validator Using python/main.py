email = input("Enter your Email : ")

if len(email)>=8:
    
    if email[0].isalpha():
        
        if ("@" in email) and (email.count("@") == 1):
            pass
        else:
            print("Invalid Email: Your email must contain @ and Your email must not contain @ more than once")
        
    else:
        print("Invalid Email: First character must be alphabet !")

else:
    print("Invalid Email: Your email length must be 7 or higher")