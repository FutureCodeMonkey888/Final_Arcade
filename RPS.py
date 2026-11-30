import random
import getpass
from scores import display_score, save_score

CHOICES = ("paper", "scissors", "rock")


def decide_winner(player_one, player_two):
    """return the winner, a draw result, or an invalid-choice message."""
    # converts both players' choices to lowercase to make the comparison case-insensitive
    # if an input is invalid, it returns an error message
    player_one = player_one.lower()
    player_two = player_two.lower()
    if player_one not in CHOICES or player_two not in CHOICES:
        return 'please enter rock, paper or scissors'
    elif player_one == player_two:
        return 'no one'
    elif player_one == 'scissors' and player_two == 'rock':
        return player_two
    elif player_one == 'rock' and player_two == 'paper':
        return player_two
    elif player_one == 'paper' and player_two == 'scissors':
        return player_two
    else:
        return player_one

def play_rps():
    """run a two-player match until someone wins three rounds."""
    p1name = [input("Player 1 name: ").strip(), 0]
    p2name = [input("Player 2 name: ").strip(), 0]
    print("Enter rock, paper or scissors, first to three wins, wins!")
    while p1name[1] < 3 and p2name[1] < 3:
        player_one = getpass.getpass("Player 1 choice: ") #hide input
        player_two = input("Player 2 choice: ") 
        result = decide_winner(player_one, player_two)
        if result == player_one.lower():
            save_score("rock_paper_scissors", p1name[0], 1)
            p1name[1] += 1
        elif result == player_two.lower():
            save_score("rock_paper_scissors", p2name[0], 1)
            p2name[1] += 1
        if p1name[1] >= 3:
            print("================================================================")
            print(f"The winner is {p1name[0]}!")
        elif p2name[1] >= 3:
            print("================================================================")
            print(f"The winner is {p2name[0]}!")
        elif result == 'please enter rock, paper or scissors':
            print("================================================================")
            print(result)
        else:
            print("================================================================")
            print(f"Result: {result} wins, Another round {p1name[0]}! , {p2name[0]}")

    display_score("rock_paper_scissors", p1name[0])
    display_score("rock_paper_scissors", p2name[0])


def play_rps_CPU():
    """run a match against the cpu, avoiding consecutive repeated choices."""
    p1name = [input("Player 1 name: ").strip(), 0]
    p2name = ["CPU", 0]
    previous_cpu_choice = None
    print("Enter rock, paper or scissors, first to three wins, wins!")
    while p1name[1] < 3 and p2name[1] < 3:
        player_one = input("Player 1 choice: ")
        available_choices = [
            choice for choice in CHOICES if choice != previous_cpu_choice
        ]
        player_two = random.choice(available_choices)
        previous_cpu_choice = player_two
        print(f"CPU choice: {player_two}")
        result = decide_winner(player_one, player_two)
        if result == player_one.lower():
            save_score("rock_paper_scissors", p1name[0], 1)
            p1name[1] += 1
        elif result == player_two:
            p2name[1] += 1
        if p1name[1] >= 3:
            print("================================================================")
            print(f"The winner is {p1name[0]}!")
        elif p2name[1] >= 3:
            print("================================================================")
            print(f"The winner is {p2name[0]}!")
        elif result == 'please enter rock, paper or scissors':
            print("================================================================")
            print(result)
        else:
            print("================================================================")
            print(f"Result: {result} wins, Another round {p1name[0]}! , {p2name[0]}")

    display_score("rock_paper_scissors", p1name[0])


def RPS():
    """show the menu and start the selected rock-paper-scissors match."""
    print("Welcome to Rock Paper Scissors!")
    print("1. Play against another player")
    print("2. Play against the CPU")
    print("3. return to the main arcade menu")
    choice = input("Enter your choice: ")

    if choice == "1":
        play_rps()
    elif choice == "2":
        play_rps_CPU()
    elif choice == "3":
        print("Returning to the main arcade menu!")
    else:
        print("Invalid choice. Please try again.")
