"""Start the game: python3 pac-man.py config.json"""

import sys

from config.loader import load_config
from storage.paths import writable_path

try:
    import pygame

    from game.app import App
except ImportError as error:
    print(f"Error: {error}. Run 'make install' first.")
    sys.exit(1)


def main() -> int:
    """Check the arguments, load the config and run the game.

    Returns:
        The exit code: 0 on success, 1 on an error.
    """
    arguments = sys.argv[1:]
    if getattr(sys, "frozen", False) and not arguments:
        # Packaged game opened with a double click
        arguments = [writable_path("config.json")]
    if len(arguments) != 1:
        print("Usage: python3 pac-man.py config.json")
        return 1

    config = load_config(arguments[0])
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
