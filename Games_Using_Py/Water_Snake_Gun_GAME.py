# For to generate random number/characters
import random



# Computer = random.choice([0, 1, -1])
# you = int(input("Enter your choice [-1, 0, 1]: "))
# print("")
# if (you == 1 or you == -1 or you ==0):
#     you_dict = {1: "Snake", 0: "Gun", -1: "Water"}
#     print(f"Your Choice :{you_dict[you]}\nComputer    :{you_dict[Computer]}")

#     print("-"*15)
#     if Computer == you:
#         print("Its draw 🤷‍♂️")


#     else:
        
#         if(Computer == -1 and you == 1):
#             print("You won 😊")   
            
#         elif(Computer == -1 and you == 0):
#             print("You lose 🥴")    
            
#         elif(Computer == 1 and you == -1):
#             print("You lose 🥴")    

#         elif(Computer == 0 and you == 1):
#             print("You lose 🥴")    

#         elif(Computer == 0 and you == -1):
#             print("You won 😊")    

#         elif(Computer == 1 and you == 0):
#             print("You won 😊")    
#         else:
#             print("Something wrong !!")
#     print("-"*15,"\n")
# else:
#     you=int(input("Invalid Choice !! Try (1,0,-1) : "))
    
    

computer = random.choice([0, 1, -1])
you_dict= {"s":"Snake", "g":"Gun", "w":"Water" } 
your_dict = { "s":1, "g":0, "w":-1}
rev_dict = { 1: "Snake", 0: "Gun", -1: "Water"}


while True:
    try:
        print("-" * 15)
        # print("Water: -1\nGun  : 0\nSnake: 1 ")
        # print("-" * 15)
        you_p = str(input("Enter your choice [ s, w, g]: "))
        if you_p in your_dict:
            break
        else:
            print("Invalid Choice! Please enter -1, 0, or 1.\n")
    except ValueError:
        print("Invalid input! Please enter a number (-1, 0, or 1).\n")

you = your_dict[you_p]


print(f"\nYour Choice :{rev_dict[you]}")
print(f"Computer    :{rev_dict[computer]}")
print("-" * 15)

if computer == you:
    print("It's a draw 🤷‍♂️")

elif (you == 1 and computer == -1) or (you == -1 and computer == 0) or (you == 0 and computer == 1):
    print("You won 😊")
else:
    print("You lose 🥴")

print("-" * 15, "\n")



