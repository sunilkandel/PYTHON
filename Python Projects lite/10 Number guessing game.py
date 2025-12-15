# Python Number guessing game
import random as r

lowest_number = 1
highest_number = 100

answer = r.randint(lowest_number, highest_number)

guesses = 0
is_running = True

print("_________________________________________________________")
print("Namaste customer!! Welcome to Python Number Guessing Game ")
print(f"Rules: \n1. Enter Your guess between {lowest_number} and {highest_number}. \n2. Try to match the exact number that computer guessed. (We will guide you find it)")
print("_________________________________________________________")

while is_running:
    guess = input("Enter your guess: ")
    
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        
        if guess < lowest_number or guess > highest_number:
            print(f"Please enter Your guess between {lowest_number} and {highest_number}.")
            print("_________________________________________________________")
            
        elif guess > answer:
            print("Too high! Try again.........\n")
            
        elif guess < answer:
            print("Too low! Try again..........\n")
            
        else:
            print("_________________________________________________________")
            print(f"Correct Answer! Your answer is {answer}.")
            print(f"Excellent!! You are such a genius🫡.")
            print("_________________________________________________________")
            is_running = False
    else:
        print(f"Invalid input! Please enter Your guess between {lowest_number} and {highest_number}.")
        print("_________________________________________________________")