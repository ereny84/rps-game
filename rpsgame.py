import random
import sys
import time
import os

def load_score(filename="scores.txt"):
    if not os.path.exists(filename):
        return {'player': 0, 'computer': 0, 'ties': 0}

    with open(filename, "r") as f:
        data = f.read().strip().split(",")
        return {
            "player": int(data[0]),
            "computer": int(data[1]),
            "ties": int(data[2])
        }


def save_score(score, filename="scores.txt"):
    with open(filename, "w") as f:
        f.write(f"{score['player']},{score['computer']},{score['ties']}")


def display_score(score):
    print(f"Player won {score['player']} times. Congrats!")
    print(f"Computer won {score['computer']} times. Sorry!")
    print(f"{score['ties']} games ended up as a draw!\n")


print("\nWelcome to Rock, Paper, Scissors game!")
time.sleep(0.5)

ROCK = 1
PAPER = 2
SCISSORS = 3
MOVES = {ROCK: "Rock", PAPER: "Paper", SCISSORS: "Scissors"}

score = load_score()

play = True

while play:
    player_move = 0

    while player_move not in [ROCK, PAPER, SCISSORS]:
        try:
            player_move = int(input("\nEnter your move (1 for Rock, 2 for Paper, 3 for Scissors): "))
            if player_move not in [ROCK, PAPER, SCISSORS]:
                print("You have to enter 1, 2 or 3.")
        except ValueError:
            print("You have to enter 1, 2 or 3.")

    computer_move = random.choice([ROCK, PAPER, SCISSORS])

    print(f"\nYour move was {MOVES[player_move]}.")
    print(f"Computer move was {MOVES[computer_move]}.")

    if player_move == computer_move:
        print("\nDraw! 🤝\n")
        score['ties'] += 1

    elif (player_move == ROCK and computer_move == SCISSORS) or \
            (player_move == PAPER and computer_move == ROCK) or \
            (player_move == SCISSORS and computer_move == PAPER):
        print("\nYou won! 🎉\n")
        score['player'] += 1

    else:
        print("\nComputer won! 💻\n")
        score["computer"] += 1

    time.sleep(0.7)
    display_score(score)

    choice = 0
    while choice not in [1, 2]:
        try:
            choice = int(input("Do you want to play again (1 for Yes, 2 for No): "))
            if choice not in [1, 2]:
                print("You have to enter 1 or 2 to continue.")
        except ValueError:
            print("You have to enter 1 or 2 to continue.")

    if choice == 1:
        play = True
    else:
        play = False

save_score(score)
print(f"\nBefore you go, your score was {score['player']}.")
print(f"Computer score was {score['computer']}.")
print(f"{score['ties']} games ended up as a draw!\n")

print("Thanks for playing, see you next time!")
time.sleep(0.5)
print("Program is closing...")
time.sleep(2)

sys.exit(0)
