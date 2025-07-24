import random

names = ["harish","darsan","arun","sasi","nishanth","gowri"]
ranchoice = random.choice(names)
guesses = 0
is_running = True

while is_running:
    print(f"choose one from this {names}:")
    guess = input(" enter your choice: ")
    guesses = guesses + 1
    if guess == ranchoice:
        print(f"you got it! that's {ranchoice}")
        is_running = False
    elif guess.isdigit():
        print("enter a valid one")
    else:
        print("Fuck You!")

print(f"number of guesses: {guesses}")