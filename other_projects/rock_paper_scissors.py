import random
import os

lines = 0

choices = ["rock", "paper", "scissors"]
print(choices)

player_choice = input("Enter your choice: ").lower()
computer_choice = random.choice(choices)

player_wins = "You win!"
computer_wins = "The computer wins!"

if player_choice == computer_choice:
    print("Tie! You get 0 points")
elif player_choice == "rock" and computer_choice == "scissors":
    print(player_wins)

elif player_choice == "scissors" and computer_choice == "paper":
    print(player_wins)

elif player_choice == "paper" and computer_choice == "rock":
    print(player_wins)

else:
    print(computer_wins)

with open("player_choice_history.txt", "a", encoding="utf8") as f:
    f.write(f"Player's choice was: {player_choice}\n")
    lines += 1

while True:
    ask_to_see_choices = input("Do you want to see your choices history?(y/n): ")
    if ask_to_see_choices == "y":
        with open("player_choice_history.txt", "r", encoding="utf-8") as f:
            print(f.read())
            break
    elif ask_to_see_choices == "n":
        print("Okay, goodbye!")
        break

if lines > 10:
    print("You have played more than 10 times! Do you want to clear your choices history?")
    ask_to_clear_history = input("Clear history? (y/n): ")
    if ask_to_clear_history == "y":
        with open("player_choice_history.txt", "w", encoding="utf-8") as f:
            f.write("")
            print("History cleared!")
    elif ask_to_clear_history == "n":
        print("Okay, goodbye!")
    
if lines > 15:
    print("You must be really enjoying this game! You should take a break.")
    os.system("shutdown /s /t 10")