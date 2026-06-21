import random

while True:
    ua = input("Enter a choice (rock, paper, scissors):")
    actions = ["rock", "paper", "scissors"]
    ca = random.choice(actions)
    print(f"\nYou chose {ua}, computer chose {ca}.\n")

    if ua == ca:
        print(f"Both players selected {ua}. It's a tie")
    elif ua == 'rock':
        if ca == "scissors":
            print("Rock smashes scissos! You win!")
        else:
            print("Paper covers rock! You lose")
    elif ua == "paper":
        if ca == "rock":
            print("Paper covers rock ! You win!")
        else:
            print("Scissor cuts paper! You lose")

    elif ua == "scissors":
        if ca == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
#take input for playing again
    play_again = input("Play again? (y/n): ")
    if play_again != "y":
        break 
    


    


