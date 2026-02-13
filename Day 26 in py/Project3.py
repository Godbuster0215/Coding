# Guess the fruits by description

import random as rd

# Fruit dictionary with descriptions
fruits = {
    "apple": "Red or green fruit, keeps doctor away.",
    "banana": "Yellow fruit, monkeys love it.",
    "mango": "King of fruits, very popular in summer.",
    "orange": "Citrus fruit rich in vitamin C.",
    "grapes": "Small round fruits, used to make wine.",
    "pineapple": "Spiky outside, sweet yellow inside.",
    "watermelon": "Big green fruit with lots of water.",
    "papaya": "Orange inside, good for digestion.",
    "strawberry": "Small red fruit with seeds outside.",
    "kiwi": "Brown outside, green inside with tiny seeds.",
    "cherry": "Small red fruit often on cakes.",
    "pear": "Green fruit, shape like a bulb.",
    "guava": "Green outside, pink or white inside.",
    "litchi": "Small fruit with rough red skin.",
    "pomegranate": "Full of small red juicy seeds."
}

# Select 10 random fruits
selected_fruits = rd.sample(list(fruits.keys()), 10)

win = False
hit = 0
chance = 10

print("Guess the fruit from the description!")

while chance > 0:
    # Pick a random fruit from remaining ones
    current_fruit = rd.choice(selected_fruits)
    print("\nDescription:", fruits[current_fruit])

    user_ch = input("Enter your guess: ").lower()

    if user_ch == current_fruit:
        print("Its a hit 😍")
        hit += 1
        selected_fruits.remove(current_fruit)
        if hit == 10:
            win = True
            break
    else:
        print("Missed 🥲")

    chance -= 1
    print("Chances left:", chance)

if win:
    print("Congratulations! You guessed all fruits 😫")
else:
    print("Game over! You failed to guess all fruits 😤")
    print("Remaining fruits were:", selected_fruits)
