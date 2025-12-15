# Python Rock, paper, scissors game
import random

option = ("Rock", "Paper", "Scissors")
is_playing = True

print("_____________________________________________________")
print("Welcome to Rock-Paper-Scissors Game.")
print("Game Rules: \n1. Computer and Users guesses between (Rock, Paper, and Scissors). \n2. Rock beats Scissors. \n3. Scissors beats Paper \n4. Paper beats Rock")
print("_____________________________________________________")

while is_playing:
    player = None
    computer = random.choice(option)
    
    
    while player not in option:
        player = input("Enter your guess: ")
        
    
    print("_____________________________________________________")
    print(f"Computer : {computer}")
    print(f"Player   : {player}")
    
    if player == computer:
        print("It's Tie!")
        
    elif player == "Rock" and computer == "Scissors":
        print("You Win!")
        
    elif player == "Scissors" and computer == "Paper":
        print("You Win!")
        
    elif player == "Paper" and computer == "Rock":
        print("You Win!")
        
    else:
        print("Computer Win!")
        
    print("_____________________________________________________")
    
    print()
    if not input("Play Again (y/n)").lower() == "y":
        is_playing = False
    print("_____________________________________________________")