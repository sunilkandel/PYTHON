#Hangman  game  using  python
import random as r
import time as t
from hangman_game_words import words 






hangman_art = {
    0: ("                     ",
        "                     ",
        "                     "),
  
    1: ("                 o  ",
        "                    ",
        "                    "),
  
    2: ("                 o  ",
        "                 |  ",
        "                    "),
  
    3: ("                 o  ",
        "                /|  ",
        "                    "),
  
    4: ("                 o   ",
        "                /|\\ ",
        "                    "),
  
    5: ("                 o  ",
        "                /|\\",
        "                /   "),
  
    6: ("                 o  ",
        "                /|\\",
        "                / \\")
}


# for i in range(6+1):
#     for line in hangman_art[i]:
#         print(line)
    
    
    
def display_man(incorrect_guesses):
    print("\n\n┌────────────────────────────────────┐")
    print("|                                    |")
    for line in hangman_art[incorrect_guesses]:
        print(line)
    print("|                                    |")
    print("└────────────────────────────────────┘")


def display_hint(hint, decorator):
    
    print(" " + "┌" + decorator + "─" +"┐")
    print(" " + "│| " + " | ".join(hint)+" |│")
    print(" " + "└" + decorator + "─" + "┘")


def display_answer(answer):
    print(" ".join(answer))



def main():
    print("_______________________________________________________________________")
    print("------------------ Welcome to hangman python game ---------------------\n")
    print("Game Rules:")
    print("- Showing hangman body part per wrong guess.")
    print("- Replacing '_' with guess letter if guess is correct.")
    print("- Digit and multiple letters are not allowed to input.")
    print("- If you complete a word without more than 6 wrong guesses, You Won!")
    print("- If you do more than 6 wrong guesses, You lost!")
    print("_______________________________________________________________________")
    answer = r.choice(words).lower()
    hint = ["_"] * len(answer)
    decorator = "────" * len(answer)

    incorrect_guesses = 0
    guessed_letter = set()
    is_running = True
    
    while is_running:
        display_man(incorrect_guesses)
        display_hint(hint, decorator)
        print("--------------------------------------")
        guess = input("Guess the letter : ")
        
        
        #handling multiple letter and digit in input. (Only single letter is allowed)
        if len(guess) != 1 or not guess.isalnum():
            print("Invalid input! Multiple letters or integers are not allowed.")
            continue
        
        
        #If a letter is already guessed but user enter this letter again.
        if guess in guessed_letter:
            print(f"{guess} is already guessed. Try another letter! ")
            continue
        
        
        guessed_letter.add(guess)      #append method used in sets
        
        
        #Replace the _ with the correct guess.
        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
            
        
        else:
            incorrect_guesses += 1

    
        if "_" not in hint:
            print("\n_________________________________________")
            print("Hangman:", end=" ")
            display_man(incorrect_guesses)
            print("Answer:", end="")
            display_answer(answer)
            print("You won!")
            print("_________________________________________\n")
            is_running = False
        
        elif incorrect_guesses >= len(hangman_art) - 1:
            print("\n_________________________________________")
            print("Hangman:", end=" ")
            display_man(incorrect_guesses)
            print("Answer: ", end="")
            display_answer(answer)
            print("You lost!")
            print("_________________________________________\n")
            is_running = False
            
       
        
if __name__ == "__main__":
    main()