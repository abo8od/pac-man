"""The player: movement, lives and score."""

from entities.entity import Cell, Entity, get_next_cell
from game.settings import PLAYER_BOOST_FRAMES, PLAYER_FRAMES
from maze.builder import SOLID, Grid

# Number of images in the walking animation
FRAME_COUNT = 3


def find_center(grid: Grid) -> Cell:
    """Find the starting cell of the player.

    Args:
        grid: The maze.

    Returns:
        The middle cell, or the first open cell to its left if the
        middle is a solid block.
    """
    x, y = len(grid[0]) // 2, len(grid) // 2
    while grid[y][x] == SOLID:
        x -= 1
    return x, y


class Player(Entity):
    """Pac-Man, controlled with the keyboard."""

    def __init__(self, grid: Grid, lives: int, score: int = 0) -> None:
        """Place the player in the middle of the maze.

        Args:
            grid: The maze.
            lives: Lives left.
            score: Points already earned in earlier levels.
        """
        super().__init__(grid, find_center(grid), PLAYER_FRAMES)
        self.lives = lives
        self.score = score
        self.direction = ""  # empty until the first key press
        self.next_direction = ""
        self.frame = 0

    def update(self, has_boost: bool) -> None:
        """Play one frame. The speed only changes between two moves.

        Args:
            has_boost: True with the speed cheat.
        """
        if self.next_frame():
            self.frames = PLAYER_BOOST_FRAMES if has_boost else PLAYER_FRAMES
            self.move()

    def move(self) -> None:
        """Move one cell, or stay in place if a wall blocks the way.

        The last key pressed is remembered, so the player turns as soon
        as that direction is open.
        """
        self.frame = (self.frame + 1) % FRAME_COUNT
        self.previous = self.position
        if not self.next_direction:
            return

        if get_next_cell(self.grid, self.position, self.next_direction):
            self.direction = self.next_direction
        if self.direction:
            next_cell = get_next_cell(
                self.grid, self.position, self.direction)
            self.position = next_cell or self.position

    def lose_life(self) -> None:
        """Remove a life and go back to the middle."""
        self.lives -= 1
        self.go_to_start()
