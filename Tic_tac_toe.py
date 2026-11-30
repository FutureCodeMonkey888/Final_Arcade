import random
from scores import display_score, save_score

BOARD_SIZE = 3
EMPTY_CELL = "□"
PLAYER_SYMBOL = "X"
CPU_SYMBOL = "O"


def print_grid(board):
    """display the current 3-by-3 board."""
    for row in board:
        print(" ".join(str(cell) for cell in row))


def check_winner(board, symbol):
    """check the rows, columns, and diagonals for a winning symbol."""
    for row in board:
        if all(cell == symbol for cell in row):
            return True

    for column in range(BOARD_SIZE):
        # Check each column for a winning symbol.
        if all(board[row][column] == symbol for row in range(BOARD_SIZE)):
            return True

    # Check both diagonals for a win.
    if all(board[index][index] == symbol for index in range(BOARD_SIZE)):
        return True

    if all(
        board[index][BOARD_SIZE - 1 - index] == symbol
        for index in range(BOARD_SIZE)
    ):
        return True

    return False  # remains false if no winline is found


def play_ttt():
    """run a tic-tac-toe match against the random-moving cpu."""
    board = [
        [EMPTY_CELL for _ in range(BOARD_SIZE)]
        for _ in range(BOARD_SIZE)
    ]  # 3x3 grid used to represent the TTT board

    player_name = input("Player name: ").strip()
    print(
        f"Hello {player_name}! You are {PLAYER_SYMBOL}'s, "
        f"and the CPU is {CPU_SYMBOL}'s."
    )

    moves_made = 0

    while moves_made < BOARD_SIZE * BOARD_SIZE:
        print("================================================================")
        print_grid(board)

        while True:
            try:
                # The displayed indices start at 1 to make sense to players.
                row = int(input(f"Enter the row (1-{BOARD_SIZE}): "))
                column = int(input(f"Enter the column (1-{BOARD_SIZE}): "))
            except ValueError:
                print(f"Please enter numbers from 1 to {BOARD_SIZE}.")  # check for input validity
                continue

            if not (
                1 <= row <= BOARD_SIZE
                and 1 <= column <= BOARD_SIZE
            ):
                print(f"Row and column must be between 1 and {BOARD_SIZE}.")  # check if in range
                continue

            if board[row - 1][column - 1] != EMPTY_CELL:
                print("That spot is already taken. Try again.")  # check if cell is taken
                continue

            break  # proceed to next step

        board[row - 1][column - 1] = PLAYER_SYMBOL  # place the 'x'
        moves_made += 1  # increment move counter

        if check_winner(board, PLAYER_SYMBOL):
            print("================================================================")
            print_grid(board)  # show the winning board
            print(f"Congratulations {player_name}, you win!")
            save_score("tic_tac_toe", player_name, 2)
            display_score("tic_tac_toe", player_name)
            return

        if moves_made == BOARD_SIZE * BOARD_SIZE:
            break

        empty_squares = [
            (cpu_row, cpu_column)
            for cpu_row in range(BOARD_SIZE)
            for cpu_column in range(BOARD_SIZE)
            if board[cpu_row][cpu_column] == EMPTY_CELL
        ]
        cpu_row, cpu_column = random.choice(empty_squares)
        board[cpu_row][cpu_column] = CPU_SYMBOL
        moves_made += 1
        print(f"CPU chose row {cpu_row + 1}, column {cpu_column + 1}.")

        if check_winner(board, CPU_SYMBOL):
            print("================================================================")
            print_grid(board)
            print("The CPU wins!")
            save_score("tic_tac_toe", player_name, 0)
            display_score("tic_tac_toe", player_name)
            return

    print_grid(board)
    print("It's a draw!")
    save_score("tic_tac_toe", player_name, 1)
    display_score("tic_tac_toe", player_name)
