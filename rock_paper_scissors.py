# APEX MANTIS - ROCK PAPER SCISSORS
# BEST OF 5 EDITION

import random

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0
round_number = 0

print("================================")
print(" APEX MANTIS - ROCK PAPER SCISSORS")
print("         BEST OF 5")
print("================================")

while round_number < 5 and player_score < 3 and computer_score < 3:

    player = input("\nChoose rock, paper or scissors: ").lower()

    if player not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    round_number += 1

    print("\nRound:", round_number)
    print("You chose:", player)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")

    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("You win this round!")
        player_score += 1

    else:
        print("Computer wins this round!")
        computer_score += 1

    print("\nSCOREBOARD")
    print("You:", player_score)
    print("Computer:", computer_score)

print("\n========== GAME OVER ==========")

if player_score > computer_score:
    print("CONGRATULATIONS! YOU WON!")

elif computer_score > player_score:
    print("THE COMPUTER WON!")

else:
    print("THE GAME ENDED IN A TIE!")

print("Final score:", player_score, "-", computer_score)