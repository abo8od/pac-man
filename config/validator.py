
DEFAULT_CONFIG = {
    "highscore_filename": "highscores.json",
    "lives": 3,
    "pacgum": 42,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 90,
    "levels": [
        {"level": i, "width": 800, "height": 600}
        for i in range(1, 11)
    ]
}


def warn(key, message):
    print(f"Config warning: '{key}' {message}")


def validate_int(value, key, default, minimum):
    if isinstance(value, bool) or not isinstance(value, int):
        warn(key, f"must be an integer. Using default: {default}")
        return default

    if value < minimum:
        warn(key, f"must be at least {minimum}. Using default: {default}")
        return default

    return value


def validate_string(value, key, default):
    if not isinstance(value, str) or not value.strip():
        warn(key, f"must be a non-empty string. Using default: {default}")
        return default

    return value.strip()


def validate_level(level_data, index):
    default = DEFAULT_CONFIG["levels"][0]
    key = f"levels[{index}]"

    if not isinstance(level_data, dict):
        warn(key, f"must be an object. Using default level settings.")
        return {
            "level": index + 1,
            "width": default["width"],
            "height": default["height"]
        }

    return {
        "level": validate_int(
            level_data.get("level"),
            f"{key}.level",
            index + 1,
            1
        ),
        "width": validate_int(
            level_data.get("width"),
            f"{key}.width",
            default["width"],
            1
        ),
        "height": validate_int(
            level_data.get("height"),
            f"{key}.height",
            default["height"],
            1
        )
    }


def validate_levels(value):
    if not isinstance(value, list):
        warn("levels", "must be a list. Using default levels.")
        return DEFAULT_CONFIG["levels"].copy()

    levels = []

    for index, level_data in enumerate(value):
        levels.append(validate_level(level_data, index))

    # Ensure the game has at least 10 level definitions.
    while len(levels) < 10:
        index = len(levels)
        levels.append({
            "level": index + 1,
            "width": 800,
            "height": 600
        })

    return levels


def validate_config(data):
    if not isinstance(data, dict):
        warn("config", "must be an object. Using default configuration.")
        return DEFAULT_CONFIG.copy()

    if not isinstance(data.get("config"), dict):
        warn("config", "section is missing or invalid. Using default configuration.")
        return DEFAULT_CONFIG.copy()

    data = data["config"]
    config = {}

    config["highscore_filename"] = validate_string(
        data.get("highscore_filename", DEFAULT_CONFIG["highscore_filename"]),
        "highscore_filename",
        DEFAULT_CONFIG["highscore_filename"]
    )

    config["lives"] = validate_int(
        data.get("lives", DEFAULT_CONFIG["lives"]),
        "lives",
        DEFAULT_CONFIG["lives"],
        1
    )

    config["pacgum"] = validate_int(
        data.get("pacgum", DEFAULT_CONFIG["pacgum"]),
        "pacgum",
        DEFAULT_CONFIG["pacgum"],
        1
    )

    config["points_per_pacgum"] = validate_int(
        data.get("points_per_pacgum", DEFAULT_CONFIG["points_per_pacgum"]),
        "points_per_pacgum",
        DEFAULT_CONFIG["points_per_pacgum"],
        0
    )

    config["points_per_super_pacgum"] = validate_int(
        data.get("points_per_super_pacgum", DEFAULT_CONFIG["points_per_super_pacgum"]),
        "points_per_super_pacgum",
        DEFAULT_CONFIG["points_per_super_pacgum"],
        0
    )

    config["points_per_ghost"] = validate_int(
        data.get("points_per_ghost", DEFAULT_CONFIG["points_per_ghost"]),
        "points_per_ghost",
        DEFAULT_CONFIG["points_per_ghost"],
        0
    )

    config["seed"] = validate_int(
        data.get("seed", DEFAULT_CONFIG["seed"]),
        "seed",
        DEFAULT_CONFIG["seed"],
        -float("inf")
    )

    config["level_max_time"] = validate_int(
        data.get("level_max_time", DEFAULT_CONFIG["level_max_time"]),
        "level_max_time",
        DEFAULT_CONFIG["level_max_time"],
        1
    )

    config["levels"] = validate_levels(
        data.get("levels", DEFAULT_CONFIG["levels"])
    )

    return config
