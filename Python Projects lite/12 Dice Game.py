
import random

#Unique Code
# print("\u25CF     \u250C     \u2500    \u2510    \u2502     \u2514    \u2518")
# Output:   ●          ┌         ─          ┐         │          └           ┘


# "┌─────────┐"
# "│         │"
# "│         │"
# "│         │"
# "└─────────┘"

dice_roller = {    
    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),
    
    2: ("┌─────────┐",
        "│  ●      │",
        "│         │",
        "│       ● │",
        "└─────────┘"),
    
    3: ("┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"),
    
    4: ("┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘"),
    
    5: ("┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘"),
    
    6: ("┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘"),
}


dice = []
total = 0
num_of_dice = int(input("How many dice? (1-6): "))

for die in range(num_of_dice):
    dice.append(random.randint(1,6))
    
#Print dice vertically
# for die in range(num_of_dice):
#     for line in dice_roller.get(dice[die]):
#         print(line)
    

#Print dice horizontal
for line in range(5):
    for die in dice:
        print(dice_roller.get(die)[line], end = " ")
    print()
    
    
for die in dice:
    total += die

print("_____________________________")
print(f"The total is: {total}\n")