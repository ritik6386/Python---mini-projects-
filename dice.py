import random

def dice_roller():
    dice_drawing = {
        1: [
            "┌─────────┐",
            "│         │",
            "│    ●    │",
            "│         │",
            "└─────────┘"
        ],
        2: [
            "┌─────────┐",
            "│  ●      │",
            "│         │",
            "│      ●  │",
            "└─────────┘"
        ],
        3: [
            "┌─────────┐",
            "│  ●      │",
            "│    ●    │",
            "│      ●  │",
            "└─────────┘"
        ],
        4: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│         │",
            "│  ●   ●  │",
            "└─────────┘"
        ],
        5: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│    ●    │",
            "│  ●   ●  │",
            "└─────────┘"
        ],
        6: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│  ●   ●  │",
            "│  ●   ●  │",
            "└─────────┘"
        ]
    }
    roll = input("Do u wanna roll the dice (Yes/No)  ").strip().lower()
    while roll == "yes":
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print("\ndice rolled : {} and {}".format(dice1, dice2))
        for line1, line2 in zip(dice_drawing[dice1], dice_drawing[dice2]):
            print(f"{line1}   {line2}")
            
        print()
        roll = input("Do you want to roll again (yes/no): ").strip().lower()

dice_roller()
    