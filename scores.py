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
        json.dump(scores, file, indent=2) #writes to file
