"""Read the JSON config file, with comments allowed."""

import json
from typing import Any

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
            data = json.loads(remove_comments(file.read()))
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


def remove_comments(content: str) -> str:
    """Remove #, // and /* */ comments, but keep text inside strings.

    Args:
        content: Raw text of the config file.

    Returns:
        The same text without comments.
    """
    result = []
    i = 0
    in_string = False

    while i < len(content):
        # Inside a string: copy everything
        if in_string:
            result.append(content[i])
            if content[i] == '\\':
                i += 1
                if i < len(content):
                    result.append(content[i])
            elif content[i] == '"':
                in_string = False
            i += 1

        elif content[i] == '"':
            in_string = True
            result.append(content[i])
            i += 1

        # One-line comments: skip to the end of the line
        elif content[i] == '#' or content[i:i + 2] == '//':
            while i < len(content) and content[i] != '\n':
                i += 1

        # Block comments: skip to */ (keep newlines for error messages)
        elif content[i:i + 2] == '/*':
            i += 2
            while i < len(content) and content[i:i + 2] != '*/':
                if content[i] == '\n':
                    result.append('\n')
                i += 1
            i += 2

        else:
            result.append(content[i])
            i += 1

    return ''.join(result)
