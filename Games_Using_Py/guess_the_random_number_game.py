from random import randint

n = randint(0, 100)
attempts = 0
print("-"*50 )
print("Welcome to the Guess the Random Number Game!")
print("-"*50 )

guess = -1  # Initialize guess to a number outside the range
while (guess != n):
    guess = int(input("Guess a number between 0 and 100: "))
    
    if guess < n:
        print("Too low! Try again.\n")
    elif guess > n:
        print("Too high! Try again.\n")
        
    attempts += 1

print("-"*79)
print(f"Congratulations! You've guessed the random number {n} correctly in {attempts} attempts. |")
print("-"*79 )