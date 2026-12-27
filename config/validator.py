"""Check config values and replace bad ones with safe values."""

from typing import Any

DEFAULT_CONFIG: dict[str, Any] = {
    "highscore_filename": "highscores.json",
    "lives": 3,
    "pacgum": 278,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 120
}

# Keeps the score short enough for the top of the screen
MAX_POINTS = 10_000

# Allowed (min, max) for each number. None means no maximum.
INT_LIMITS: dict[str, tuple[int, int | None]] = {
    "lives": (1, 13),
    "pacgum": (1, None),
    "points_per_pacgum": (0, MAX_POINTS),
    "points_per_super_pacgum": (0, MAX_POINTS),
    "points_per_ghost": (0, MAX_POINTS),
    "seed": (1, None),  # the generator treats 0 as "random"
    "level_max_time": (1, 300)
}


def warn(key: str, message: str, used: Any) -> None:
    """Print a config warning and the value used instead.

    Args:
        key: Name of the setting.
        message: What is wrong with it.
        used: The value used instead.
    """
    print(f"Config warning: '{key}' {message}. Using: {used}")


def validate_int(key: str, value: Any) -> int:
    """Check that a value is an integer inside its limits.

    Args:
        key: Name of the setting.
        value: Value read from the file.

    Returns:
        The value, the nearest limit if it is too small or too big,
        or the default if it is not an integer.
    """
    default: int = DEFAULT_CONFIG[key]
    minimum, maximum = INT_LIMITS[key]

    # In Python, True and False also count as integers
    if isinstance(value, bool) or not isinstance(value, int):
        warn(key, "must be an integer", default)
        return default
    if value < minimum:
        warn(key, f"must be at least {minimum}", minimum)
        return minimum
    if maximum is not None and value > maximum:
        warn(key, f"must be at most {maximum}", maximum)
        return maximum
    return value


def validate_filename(key: str, value: Any) -> str:
    """Check that a value is the name of a JSON file.

    Args:
        key: Name of the setting.
        value: Value read from the file.

    Returns:
        The name without outer spaces, or the default if not valid.
    """
    default: str = DEFAULT_CONFIG[key]
    if not isinstance(value, str) or not value.strip().endswith(".json"):
        warn(key, "must be a name that ends with .json", default)
        return default
    return value.strip()


def validate_config(data: Any) -> dict[str, Any]:
    """Check every known setting. Unknown keys are ignored.

    Args:
        data: Parsed content of the config file.

    Returns:
        A complete and safe set of settings.
    """
    if not isinstance(data, dict):
        print("Config error: the file must contain a JSON object. "
              "Using default settings.")
        return dict(DEFAULT_CONFIG)

    config: dict[str, Any] = {}
    for key, default in DEFAULT_CONFIG.items():
        if key not in data:
            warn(key, "is missing", default)
            config[key] = default
        elif key in INT_LIMITS:
            config[key] = validate_int(key, data[key])
        else:
            config[key] = validate_filename(key, data[key])
    return config
