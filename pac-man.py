"""Start the game: python3 pac-man.py config.json"""

import sys

from config.loader import load_config
from game.settings import LEVELS
from maze.builder import MazeError, build_maze, get_level_seed
from maze.pacgums import place_pacgums


def main() -> int:
    """Check the arguments, load the config and build the levels.

    Returns:
        The exit code: 0 on success, 1 on an error.
    """
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return 1

    config = load_config(sys.argv[1])

    # For now, only build each level. The game loop comes in phase 6.
    for index, size in enumerate(LEVELS):
        seed = get_level_seed(index, config["seed"])
        try:
            grid = build_maze(size, seed)
        except MazeError as error:
            print(f"Error: {error}")
            return 1
        pacgums = place_pacgums(grid, config["pacgum"],
                                config["points_per_pacgum"],
                                config["points_per_super_pacgum"])
        print(f"Level {index + 1}: seed {seed}, {len(pacgums)} pacgums")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
