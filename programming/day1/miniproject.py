import random

num = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Guess a number from 1 to 100: "))
    attempts += 1

    if guess == num:
        print(f"You guessed it in {attempts} attempts!")
        break
    elif guess < num:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")