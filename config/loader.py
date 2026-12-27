"""Read the JSON config file, with comments allowed."""

import json
from typing import Any, TextIO

from config.validator import DEFAULT_CONFIG, validate_config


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

    return validate_config(data)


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
