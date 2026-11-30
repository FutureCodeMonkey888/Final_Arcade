import json
import rps
import scores
import Tic_tac_toe
import Hangman

def arcade():
    """display the game menu until the player chooses to exit."""
    while True:
        print("===============================================================")
        print("Welcome to the Arcade! Names are case sensitive, so be careful. Enter a number to choose a game.")
        print("1. Play Rock Paper Scissors")
        print("2. Play Tic Tac Toe")
        print("3. Play Hangman")
        print("4. View Scores")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            rps.RPS()
        elif choice == "2":
            Tic_tac_toe.play_ttt()
        elif choice == "3":
            Hangman.hangman_game()
        elif choice == "4":
            with open(scores.SCORES_FILE, "r", encoding="utf-8") as file:
                scores_data = json.load(file)
                for game, players in scores_data.items():
                    print(f"\n{game.replace('_', ' ').title()} Leaderboard")
                    if not players:
                        print("No scores yet.")
                        continue

                    ranked_players = sorted(
                        players,
                        key=lambda player: player["score"],
                        reverse=True,
                    )
                    for rank, player in enumerate(ranked_players, start=1):
                        print(f"{rank}. {player['player']} - {player['score']} points")
        elif choice == "5":
            print("See you soon!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    arcade()