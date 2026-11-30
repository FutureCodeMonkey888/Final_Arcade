import builtins
import contextlib
import io

import Hangman
import RPS
import Tic_tac_toe


def test_decide_winner():
    assert RPS.decide_winner("rock", "scissors") == "rock"
    assert RPS.decide_winner("rock", "paper") == "paper"
    assert RPS.decide_winner("rock", "rock") == "no one"
    assert (RPS.decide_winner("lizard", "rock") == "please enter rock, paper or scissors")


def check_winner_on_board(board):
    original_grid = Tic_tac_toe.TTT_grid
    try:
        Tic_tac_toe.TTT_grid = board
        return Tic_tac_toe.check_winner("X")
    finally:
        Tic_tac_toe.TTT_grid = original_grid


def test_check_winner_detects_a_win():
    board = [["X", "X", "X"], ["O", " ", "O"], [" ", "O", " "]]
    assert check_winner_on_board(board) is True


def test_check_winner_returns_false_without_a_winner():
    board = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
    assert check_winner_on_board(board) is False


def play_hangman_for_test(guesses):
    inputs = iter(guesses)
    output = io.StringIO()
    original_setup = Hangman.hangman_setup
    original_input = builtins.input

    Hangman.hangman_setup = lambda: (
        "testplayer",
        "ab",
        ["stage"] * 7,
        ["_", "_"],
    )
    builtins.input = lambda prompt="": next(inputs)

    try:
        with contextlib.redirect_stdout(output):
            Hangman.hangman_game()
    finally:
        Hangman.hangman_setup = original_setup
        builtins.input = original_input

    return output.getvalue()


def test_hangman_normal_win_awards_all_guesses():
    output = play_hangman_for_test(["a", "b"])
    assert "You saved timmy, testplayer!" in output


def test_hangman_rejects_repeated_letter():
    output = play_hangman_for_test(["x", "X", "a", "b"])
    assert "You already guessed that letter." in output


def run_tests():
    test_decide_winner()
    test_check_winner_detects_a_win()
    test_check_winner_returns_false_without_a_winner()
    test_hangman_normal_win_awards_all_guesses()
    test_hangman_rejects_repeated_letter()
    print("All game tests passed.")


if __name__ == "__main__":
    run_tests()
