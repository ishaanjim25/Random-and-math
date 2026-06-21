import random

print("Number guessing game(ONLY 3 CHANCE)\n")
num=random.randint(1,20)
chances=0
print("Guess a number between 1 to 20.")

while chances <3:
    guess=int(input("Enter  your guess: "))
    if guess==num:
        print("Congradualation you WON!!!")
        break
    elif guess <num:
        print("Guess too low, guess a higher number")
    else:
        print("Guess too high, guess a lower number")
    chances += 1
if not chances <3:
    print("You lose, number is  ", num)