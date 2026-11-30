import random
from scores import save_score

TTT_grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] #3x3 grid used to represent the TTT board 

def print_grid():
    """display the current 3-by-3 board."""
    for row in TTT_grid:
        print(" ".join(str(cell) for cell in row))

def check_winner(symbol):
    """check the rows, columns, and diagonals for a winning symbol."""
    for row in TTT_grid:
        if all(cell == symbol for cell in row):
            return True

    for column in range(3):
        if all(TTT_grid[row][column] == symbol for row in range(3)): #checks for wins in the columns and rows 
            return True

        if all(TTT_grid[index][index] == symbol for index in range(3)): # checks for wins in the diagonal 
            return True

        if all(TTT_grid[index][2 - index] == symbol for index in range(3)): # checks for wins in the other diagonal
            return True

    return False # remains false if no winline is found


def play_ttt():
    """run a tic-tac-toe match against the random-moving cpu."""

    global TTT_grid
    TTT_grid = [["□", "□", "□"], ["□", "□", "□"], ["□", "□", "□"]] #3x3 grid used to represent the TTT board

    player_name = input("Player name: ").strip()
    print(f"Hello {player_name}! You are X's, and the CPU is O's.")

    moves_made = 0

    while moves_made < 9:
        print("================================================================")
        print_grid()

        while True:
            try:
                row = int(input("Enter the row (1-3): ")) # bumped up the index by 1 to make rows and columns make sense for players
                column = int(input("Enter the column (1-3): "))
            except ValueError:
                print("Please enter numbers from 1 to 3.") # check for input validaty
                continue

            if not (1 <= row <= 3 and 1 <= column <= 3):
                print("Row and column must be between 1 and 3.") # check if in range
                continue

            if TTT_grid[row - 1][column - 1] != "□":
                print("That spot is already taken. Try again.") # check if cell is taken
                continue

            break # proceed to next step

        TTT_grid[row - 1][column - 1] = "X" # place the 'x'
        moves_made += 1 # increment move counter

        if check_winner("X"):
            print("================================================================")
            print_grid() # show the winning board
            print(f"Congratulations {player_name}, you win!")
            save_score("tic_tac_toe", player_name, 2)
            return

        if moves_made == 9:
            break

        empty_squares = [
            (cpu_row, cpu_column)
            for cpu_row in range(3)
            for cpu_column in range(3)
            if TTT_grid[cpu_row][cpu_column] == "□"
        ]
        cpu_row, cpu_column = random.choice(empty_squares)
        TTT_grid[cpu_row][cpu_column] = "O"
        moves_made += 1
        print(f"CPU chose row {cpu_row + 1}, column {cpu_column + 1}.")

        if check_winner("O"):
            print("================================================================")
            print_grid()
            print("The CPU wins!")
            save_score("tic_tac_toe", player_name, 0)
            return

    print_grid()
    print("It's a draw!")
    save_score("tic_tac_toe", player_name, 1)
