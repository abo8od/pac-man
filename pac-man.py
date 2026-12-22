"""Start the game: python3 pac-man.py config.json"""

import sys

from config.loader import load_config
from game.settings import LEVELS


def main() -> int:
    """Check the arguments and load the config.

    Returns:
        The exit code: 0 on success, 1 on wrong usage.
    """
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return 1

    config = load_config(sys.argv[1])

    # Phase 1 only shows the settings. The game loop comes in phase 6.
    print(f"Loaded {len(LEVELS)} levels with these settings:")
    for key, value in config.items():
        print(f"  {key}: {value}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
