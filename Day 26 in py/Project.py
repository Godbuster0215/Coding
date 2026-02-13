# Create a guess the number game

import random as rd

comp_ch = rd.randint(1, 30)

# print(comp_ch)

win = False

chance = 5

while chance > 0:
    user_ch = int(input("Enter your guess(1 - 30) :"))
    if user_ch == comp_ch:
        win = True
        break
    elif user_ch < comp_ch:
        print("Too low! Guess higher")
    else:
        print("Too high! Guess lower")
    chance -=1

if win:
    print("Congratulations! You guessed the number.")
else:
    print