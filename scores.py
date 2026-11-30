import json
from pathlib import Path

SCORES_FILE = Path(__file__).with_name("scores.json")


def save_score(game, player, points=1):
    """add points to a player's existing or new score record."""
    try:
        with SCORES_FILE.open("r", encoding="utf-8") as file:
            scores = json.load(file)
    except FileNotFoundError:
        scores = {}

    players = scores.setdefault(game, [])
    player_record = next(
        (record for record in players if record["player"] == player),
        None,
    )

    if player_record is None:
        players.append({"player": player, "score": points})
    else:
        player_record["score"] += points

    with SCORES_FILE.open("w", encoding="utf-8") as file:
        json.dump(scores, file, indent=2)


def display_score(game, player):
    """display a player's cumulative score for a game."""
    try:
        with SCORES_FILE.open("r", encoding="utf-8") as file:
            scores = json.load(file)
    except FileNotFoundError:
        scores = {}

    player_record = next(
        (
            record
            for record in scores.get(game, [])
            if record["player"] == player
        ),
        None,
    )
    total = player_record["score"] if player_record else 0
    game_name = game.replace("_", " ")
    print(f"{player}, your total score in {game_name}: {total} points.")
