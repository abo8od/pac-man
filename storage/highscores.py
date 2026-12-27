"""Load and save the 10 best scores in a JSON file."""

import json
from typing import Any

MAX_SCORES = 10
MAX_NAME_LENGTH = 10

# One line of the table: (name, score)
Highscore = tuple[str, int]


def is_name_character(character: str) -> bool:
    """Check that a character is allowed in a player name.

    Args:
        character: The typed character.

    Returns:
        True for letters, digits and spaces.
    """
    return character.isalnum() or character == " "


def read_entry(entry: Any) -> Highscore | None:
    """Check one entry of the file.

    Args:
        entry: Anything found in the file.

    Returns:
        The name and score, or None if the entry is not valid.
    """
    if not isinstance(entry, dict):
        return None
    name, score = entry.get("name"), entry.get("score")
    if not isinstance(name, str) or not 0 < len(name) <= MAX_NAME_LENGTH:
        return None
    if not all(is_name_character(character) for character in name):
        return None
    if isinstance(score, bool) or not isinstance(score, int) or score < 0:
        return None
    return name, score


def keep_best(scores: list[Highscore]) -> list[Highscore]:
    """Sort the scores and keep the best ones.

    Args:
        scores: Scores in any order.

    Returns:
        Up to 10 scores, highest first.
    """
    return sorted(scores, key=lambda entry: entry[1],
                  reverse=True)[:MAX_SCORES]


def load_highscores(path: str) -> list[Highscore]:
    """Read the highscores. Bad entries are skipped.

    Args:
        path: The highscore file.

    Returns:
        Up to 10 scores, highest first. Empty if there is no usable file.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []  # normal before the first saved score
    except (OSError, ValueError, RecursionError) as error:
        print(f"Highscore error: cannot read '{path}' ({error}).")
        return []

    if not isinstance(data, list):
        print(f"Highscore error: '{path}' must contain a list.")
        return []
    entries = [read_entry(entry) for entry in data]
    scores = [entry for entry in entries if entry]
    if len(scores) < len(data):
        print(f"Highscore warning: skipped {len(data) - len(scores)} "
              f"bad entries in '{path}'.")
    return keep_best(scores)


def save_highscores(path: str, scores: list[Highscore]) -> None:
    """Write the highscores.

    Args:
        path: The highscore file.
        scores: The scores to save.
    """
    data = [{"name": name, "score": score} for name, score in scores]
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except (OSError, ValueError) as error:
        print(f"Highscore error: cannot save '{path}' ({error}).")


def add_highscore(path: str, scores: list[Highscore],
                  new: Highscore) -> list[Highscore]:
    """Add a score if it is in the 10 best, and save the file.

    Args:
        path: The highscore file.
        scores: The scores so far.
        new: The name and score to add.

    Returns:
        The new 10 best scores, highest first.
    """
    best = keep_best(scores + [new])
    save_highscores(path, best)
    return best
