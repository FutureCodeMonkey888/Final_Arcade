import builtins
import contextlib
import io

import Hangman
import rps
import Tic_tac_toe


def test_decide_winner():
    """Check wins, draws, and invalid choices in Rock-Paper-Scissors."""
    assert rps.decide_winner("rock", "scissors") == "rock"
    assert rps.decide_winner("rock", "paper") == "paper"
    assert rps.decide_winner("rock", "rock") == "no one"
    assert (rps.decide_winner("lizard", "rock") == "please enter rock, paper or scissors")


def test_check_winner_detects_a_win():
    """Check that a complete row is detected as a win."""
    board = [["X", "X", "X"], ["O", " ", "O"], [" ", "O", " "]]
    assert Tic_tac_toe.check_winner(board, "X") is True


def test_check_winner_returns_false_without_a_winner():
    """Check that a board without a winning line is not a win."""
    board = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
    assert Tic_tac_toe.check_winner(board, "X") is False


def test_check_winner_detects_columns_and_diagonals():
    """Check that column and both diagonal wins are detected."""
    boards = [
        [["X", "O", "O"], ["X", "O", " "], ["X", " ", "O"]],
        [["X", "O", "O"], ["O", "X", " "], [" ", "O", "X"]],
        [["O", "O", "X"], ["O", "X", " "], ["X", " ", "O"]],
    ]
    assert all(Tic_tac_toe.check_winner(board, "X") for board in boards)


def test_hangman_prints_initial_drawing_and_has_example_word():
    """Check Hangman's initial drawing and a sample word in its word list."""
    output = io.StringIO() # StringIO captures printed output in memory so the drawing can be checked.
    original_setup = Hangman.hangman_setup
    original_save_score = Hangman.save_score
    original_input = builtins.input

    Hangman.hangman_setup = lambda: (
        "testplayer",
        "a",
        Hangman.load_hanged_man(),
        ["_"],
    )
    Hangman.save_score = lambda game, player, points: None
    builtins.input = lambda prompt="": "a"

    try:
        with contextlib.redirect_stdout(output):
            Hangman.hangman_game()
    finally:
        Hangman.hangman_setup = original_setup
        Hangman.save_score = original_save_score
        builtins.input = original_input

    expected_art = (
        "      _______\n"
        "     |/      |\n"
        "     |\n"
        "     |\n"
        "     |\n"
        "     |\n"
        "     |\n"
        "_____|___"
    )
    assert expected_art in output.getvalue()
    assert "apple" in Hangman.load_words()


def run_tests():
    test_decide_winner()
    test_check_winner_detects_a_win()
    test_check_winner_returns_false_without_a_winner()
    test_check_winner_detects_columns_and_diagonals()
    test_hangman_prints_initial_drawing_and_has_example_word()
    print("All game tests passed.")


if __name__ == "__main__":
    run_tests()
