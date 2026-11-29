import RPS
import scores
import Tic_tac_toe

if __name__ == "__main__":
    while True:
        print("Welcome to the Arcade!")
        print("1. Play Rock Paper Scissors")
        print("2. Play Tic Tac Toe")
        print("3. View Scores")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            RPS.play_rps()
        elif choice == "2":
            Tic_tac_toe.play_ttt()
        elif choice == "3":
            with open(scores.SCORES_FILE, "r", encoding="utf-8") as file:
                scores_data = file.read()
                print(scores_data)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")