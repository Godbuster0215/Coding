# Sink the ship
# 1-30 3 -> ship 12 3 9

import random as rd

ship = rd.sample(range(1, 31), 3)
#print(ship)

win = False

hit = 0
chance = 10

while chance > 0:
    user_ch = int(input("Enter your guess (1-30) do not repeat the number :"))
    if user_ch in ship:
        print("its a hit 😍")
        hit = hit + 1
        ship.remove(user_ch)
        if hit == 3:
            win = True
            break
    else:
        print("Missed 🥲")
    chance = chance - 1
if win:
    print("Congratulations! you sunk the ship 😫")
else:
    print("Game over! You failed to sink the ship. 😤 ship was", ship)