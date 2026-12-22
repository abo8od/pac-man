"""Start the game: python3 pac-man.py config.json"""

import sys

import pygame

from config.loader import load_config
from game.app import App


def main() -> int:
    """Check the arguments, load the config and run the game.

    Returns:
        The exit code: 0 on success, 1 on an error.
    """
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return 1

    config = load_config(sys.argv[1])
    try:
        pygame.init()
        App(config).run()
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
    except Exception as error:
        # Last safety net: a message, never a traceback
        print(f"Error: {error}")
        return 1
    finally:
        pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
