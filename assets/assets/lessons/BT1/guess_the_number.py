import random

secret = random.randint(1, 20)
tries = 0
print("I chose a number between 1 and 20.")
while True:
    guess = int(input("Your guess: "))
    tries += 1
    if guess < secret:
        print("Too small")
    elif guess > secret:
        print("Too big")
    else:
        print("Correct! You found it in", tries, "tries")
        break
