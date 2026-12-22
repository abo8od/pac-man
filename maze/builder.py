"""Build mazes with the external mazegenerator package."""

import random

# Each cell is a number from 0 to 15. Its 4 bits are its walls:
# 1 = up, 2 = right, 4 = down, 8 = left.
Grid = list[list[int]]

# A cell closed on all 4 sides: a solid block of the "42" logo
SOLID = 15

MAX_RANDOM_SEED = 1_000_000

# The generator resets Python's shared random with our seed.
# This one is separate, so level seeds stay truly random.
_seed_picker = random.SystemRandom()


class MazeError(Exception):
    """The maze generator is missing or failed."""


def get_level_seed(level_index: int, first_seed: int) -> int:
    """Choose the seed of a level.

    Args:
        level_index: Level number, starting at 0.
        first_seed: Seed from the config, used by the first level only.

    Returns:
        The config seed for level 0, a random seed for the others.
    """
    if level_index == 0:
        return first_seed
    return _seed_picker.randint(1, MAX_RANDOM_SEED)


def build_maze(size: tuple[int, int], seed: int) -> Grid:
    """Generate a maze.

    Args:
        size: (width, height) in cells.
        seed: The same seed always gives the same maze.

    Returns:
        The wall number of every cell, read as grid[y][x].

    Raises:
        MazeError: If the package is missing or fails.
    """
    try:
        # Imported here so a missing package gives a clear message
        from mazegenerator import MazeGenerator

        # perfect=False adds loops, as the subject asks
        grid: Grid = MazeGenerator(size=size, perfect=False, seed=seed).maze
    except ImportError as error:
        raise MazeError("mazegenerator is not installed, "
                        "run 'make install'") from error
    except Exception as error:
        raise MazeError(f"maze generation failed: {error}") from error
    return grid
