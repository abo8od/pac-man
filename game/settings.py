"""Fixed game settings that are not in the config file."""

# Window size and maze cell size, in pixels
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
CELL_SIZE = 40

FPS = 60  # frames per second

# Frames needed to move by one cell: fewer frames means faster
PLAYER_FRAMES = 12
PLAYER_BOOST_FRAMES = 9
GHOST_FRAMES = 30
EATEN_FRAMES = 6  # an eaten ghost running home

# A ghost touches the player closer than this, in cells
TOUCH_DISTANCE = 0.3

# Sound volumes, from 0.0 (silent) to 1.0 (as recorded)
GHOST_VOLUME = 1.0
SUPER_PACGUM_VOLUME = 1.0
PACGUM_VOLUME = 0.5  # lower, because it plays all the time
FADE_TIME = 40  # milliseconds to stop a sound without a click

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
