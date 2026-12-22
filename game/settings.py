"""Fixed game settings that are not in the config file."""

# Window size and maze cell size, in pixels
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
CELL_SIZE = 40

FPS = 60  # frames per second

# Maze size of each level, in cells: (width, height)
LEVELS: list[tuple[int, int]] = [
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15),
    (20, 15)
]
