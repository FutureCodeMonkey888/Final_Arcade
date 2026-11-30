# Final_Arcade
Used for K.T's final arcade project, set "C".

This is a small, menu-driven arcade that runs in the terminal.

## Games included
- Hangman
- Rock Paper Scissors
- Tic Tac Toe

## Running the arcade

- Open the folder and run the Main_Arcade.py file

## Scoring
Scores are saved in `scores.json`, shown on the leaderboard, and displayed to players after each game. The end-of-game score is the player's cumulative total for that game.

- Rock Paper Scissors awards a point for each round won. The first player to win three rounds wins the match.
- Tic Tac Toe awards 2 points for a player win, 1 point for a draw, and 0 points for a loss.
- Hangman awards 1 point for each unused guess, up to 6 points.

## Tests

- The tests are stored in testing.py, run the file to run the tests