import random

options = ("rock", "paper", "scissor")

player = None
computer = random.choice(options)

while player not in options:
    player = input("Enter a choice (rock, paper , scissor): ")

print(f"player: {player}]")
print(f"computer: {computer}")


if player == computer:
    print("it's a tie!")
elif player == "rock" and computer == "scissor":
    print("You Win!")
elif player == "paper" and computer == "rock":
    print("You Win!")
elif player == "scissor" and computer == "paper":
    print("You Win!")
else:
    print("You Lose!")   
play_again = input("play again? (y/n): ").lower()
if play_again == "y":
    