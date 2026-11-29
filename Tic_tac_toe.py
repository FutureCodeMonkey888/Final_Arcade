import random
from scores import save_score

TTT_grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

def print_grid():
    """Print the current Tic-Tac-Toe board."""
    for row in TTT_grid:
        print(" ".join(str(cell) for cell in row))

def check_winner(symbol):
    """Return True if symbol has won the game."""
    for row in TTT_grid:
        if all(cell == symbol for cell in row):
            return True

    for column in range(3):
        if all(TTT_grid[row][column] == symbol for row in range(3)):
            return True

    if all(TTT_grid[index][index] == symbol for index in range(3)):
        return True

    if all(TTT_grid[index][2 - index] == symbol for index in range(3)):
        return True

    return False


def play_ttt():
    """Play one Tic-Tac-Toe session against a random-moving CPU."""
    global TTT_grid
    TTT_grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

    player_name = input("Player name: ").strip()
    print(f"Hello {player_name}! You are X, and the CPU is O.")

    moves_made = 0

    while moves_made < 9:
        print_grid()

        while True:
            try:
                row = int(input("Enter the row (0-2): "))
                column = int(input("Enter the column (0-2): "))
            except ValueError:
                print("Please enter numbers from 0 to 2.")
                continue

            if not (0 <= row <= 2 and 0 <= column <= 2):
                print("Row and column must be between 0 and 2.")
                continue

            if TTT_grid[row][column] != 0:
                print("That spot is already taken. Try again.")
                continue

            break

        TTT_grid[row][column] = "X"
        moves_made += 1

        if check_winner("X"):
            print_grid()
            print(f"Congratulations {player_name}, you win!")
            save_score("tic_tac_toe", player_name, 2)
            return

        if moves_made == 9:
            break

        empty_squares = [
            (cpu_row, cpu_column)
            for cpu_row in range(3)
            for cpu_column in range(3)
            if TTT_grid[cpu_row][cpu_column] == 0
        ]
        cpu_row, cpu_column = random.choice(empty_squares)
        TTT_grid[cpu_row][cpu_column] = "O"
        moves_made += 1
        print(f"CPU chose row {cpu_row}, column {cpu_column}.")

        if check_winner("O"):
            print_grid()
            print("The CPU wins!")
            save_score("tic_tac_toe", player_name, 0)
            return

    print_grid()
    print("It's a draw!")
    save_score("tic_tac_toe", player_name, 1)
