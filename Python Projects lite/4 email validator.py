#Check if email is valid or not  aaaa@gmail.com

email = input("Enter your email: ")

addr = email.index("@")


username = email[:addr]
domain = email[addr+1: ]

print(f"Your email is: {email} \nUsername: {username} \nDomain Name: {domain}")
