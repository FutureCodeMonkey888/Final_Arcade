import RPS
import scores
import Tic_tac_toe
import Hangman
import pprint as pprint # so things are easier to read

def arcade():
    if __name__ == "__main__":
        while True:
            print("Welcome to the Arcade! Names are case sensitive, so be careful! Enter a number to chose a game.")
            print("1. Play Rock Paper Scissors")
            print("2. Play Tic Tac Toe")
            print("3. Play Hangman")
            print("4. View Scores")
            print("5. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                RPS.play_rps()
            elif choice == "2":
                Tic_tac_toe.play_ttt()
            elif choice == "3":
                Hangman.hangman_game()
            elif choice == "4":
                with open(scores.SCORES_FILE, "r", encoding="utf-8") as file:
                    scores_data = file.read()
                    pprint(scores_data)
            elif choice == "5":
                print("See you soon!")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    arcade()