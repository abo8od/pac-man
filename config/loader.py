"""Read the JSON config file, with comments allowed."""

import json
import os
from typing import Any, TextIO

from config.validator import DEFAULT_CONFIG, validate_config, warn
from storage.paths import writable_path


def load_config(filename: str) -> dict[str, Any]:
    """Load and validate the config file.

    Args:
        filename: Path to the JSON config file.

    Returns:
        The checked settings, or the defaults if the file is unusable.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.loads(remove_comments(file))
    except OSError as error:
        print(f"Config error: cannot read '{filename}' "
              f"({error.strerror}). Using default settings.")
        return dict(DEFAULT_CONFIG)
    except (ValueError, RecursionError) as error:
        # ValueError covers bad JSON and bad text encoding.
        print(f"Config error: '{filename}' is not valid JSON "
              f"({error}). Using default settings.")
        return dict(DEFAULT_CONFIG)

    config = validate_config(data)
    if is_config_file(config["highscore_filename"], filename):
        config["highscore_filename"] = DEFAULT_CONFIG["highscore_filename"]
        warn("highscore_filename", "cannot be the config file",
             config["highscore_filename"])
    return config


def is_config_file(highscore_filename: str, config_filename: str) -> bool:
    """Check if saving the highscores would erase a config file.

    Args:
        highscore_filename: Where the highscores would be saved.
        config_filename: The config file in use.

    Returns:
        True if it is the file in use, or the config.json of the game.
    """
    path = writable_path(highscore_filename)
    return any(os.path.exists(config) and os.path.exists(path)
               and os.path.samefile(path, config)
               for config in (config_filename, writable_path("config.json")))


def remove_comments(file: TextIO) -> str:
    """Remove the lines that start with #.

    Args:
        file: The open config file.

    Returns:
        The other lines. A comment becomes an empty line, so the line
        numbers in error messages stay right.
    """
    return "".join("\n" if line.strip().startswith("#") else line
                   for line in file)
