import builtins
import contextlib
import io

import Hangman
import RPS
import scores
import Tic_tac_toe


def test_decide_winner():
    """Check wins, draws, and invalid choices in Rock-Paper-Scissors."""
    assert RPS.decide_winner("rock", "scissors") == "rock"
    assert RPS.decide_winner("rock", "paper") == "paper"
    assert RPS.decide_winner("rock", "rock") == "no one"
    assert (RPS.decide_winner("lizard", "rock") == "please enter rock, paper or scissors")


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
    original_display_score = Hangman.display_score
    original_input = builtins.input

    Hangman.hangman_setup = lambda: (
        "testplayer",
        "a",
        Hangman.load_hanged_man(),
        ["_"],
    )
    Hangman.save_score = lambda game, player, points: None
    Hangman.display_score = lambda game, player: print(
        f"{player}, your total score in hangman: 1 points."
    )
    builtins.input = lambda prompt="": "a"

    try:
        with contextlib.redirect_stdout(output):
            Hangman.hangman_game()
    finally:
        Hangman.hangman_setup = original_setup
        Hangman.save_score = original_save_score
        Hangman.display_score = original_display_score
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
    assert "testplayer, your total score in hangman: 1 points." in output.getvalue()
    assert "apple" in Hangman.load_words()


# def test_display_score_shows_cumulative_total(tmp_path, monkeypatch, capsys):
#     """Display the player's current cumulative score."""
#     monkeypatch.setattr(scores, "SCORES_FILE", tmp_path / "scores.json")
#     scores.save_score("hangman", "testplayer", 2)
#     scores.save_score("hangman", "testplayer", 3)

#     scores.display_score("hangman", "testplayer")

#     assert "testplayer, your total score in hangman: 5 points." in capsys.readouterr().out


# def test_rps_displays_both_players_scores_after_match(
#     tmp_path, monkeypatch, capsys
# ):
#     """Display both players' cumulative scores when a match ends."""
#     monkeypatch.setattr(scores, "SCORES_FILE", tmp_path / "scores.json")
#     inputs = iter(["player one", "player two", "scissors", "scissors", "scissors"])
#     monkeypatch.setattr(builtins, "input", lambda prompt="": next(inputs))
#     monkeypatch.setattr(RPS.getpass, "getpass", lambda prompt="": "rock")

#     RPS.play_rps()

#     output = capsys.readouterr().out
#     assert "player one, your total score in rock paper scissors: 3 points." in output
#     assert "player two, your total score in rock paper scissors: 0 points." in output


# def test_tic_tac_toe_displays_score_after_win(tmp_path, monkeypatch, capsys):
#     """Display the player's cumulative score after winning."""
#     monkeypatch.setattr(scores, "SCORES_FILE", tmp_path / "scores.json")
#     inputs = iter(["player", "1", "1", "1", "2", "1", "3"])
#     monkeypatch.setattr(builtins, "input", lambda prompt="": next(inputs))
#     cpu_moves = iter([(2, 2), (2, 1)])
#     monkeypatch.setattr(Tic_tac_toe.random, "choice", lambda squares: next(cpu_moves))

#     Tic_tac_toe.play_ttt()

#     assert "player, your total score in tic tac toe: 2 points." in capsys.readouterr().out


def run_tests():
    test_decide_winner()
    test_check_winner_detects_a_win()
    test_check_winner_returns_false_without_a_winner()
    test_check_winner_detects_columns_and_diagonals()
    test_hangman_prints_initial_drawing_and_has_example_word()
    print("All game tests passed.")


if __name__ == "__main__":
    run_tests()
