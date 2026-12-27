"""What the player and the ghosts have in common."""

from maze.builder import Grid

Cell = tuple[int, int]

# Each direction: (x step, y step, wall that blocks it)
DIRECTIONS: dict[str, tuple[int, int, int]] = {
    "U": (0, -1, 1),
    "R": (1, 0, 2),
    "D": (0, 1, 4),
    "L": (-1, 0, 8)
}


def get_next_cell(grid: Grid, cell: Cell, direction: str) -> Cell | None:
    """Find the cell reached by one step.

    Args:
        grid: The maze.
        cell: Starting (x, y) cell.
        direction: One of "U", "R", "D", "L".

    Returns:
        The next cell, or None if a wall blocks the way.
    """
    x, y = cell
    step_x, step_y, wall = DIRECTIONS[direction]
    if grid[y][x] & wall:
        return None
    return x + step_x, y + step_y


class Entity:
    """Something that moves in the maze, one cell at a time."""

    def __init__(self, grid: Grid, start: Cell, frames: int) -> None:
        """Place the entity in the maze.

        Args:
            grid: The maze.
            start: Its first cell, where it also respawns.
            frames: Frames it needs to move by one cell.
        """
        self.grid = grid
        self.start = start
        self.position = start
        # The cell it comes from, used to slide between two cells
        self.previous = start
        self.frames = frames
        self.tick = 0  # frames spent on the current move

    def next_frame(self) -> bool:
        """Count one more frame of the current move.

        Returns:
            True if the last move is over, so a new one starts.
        """
        self.tick = 1 if self.tick >= self.frames else self.tick + 1
        return self.tick == 1

    def go_to_start(self) -> None:
        """Put the entity back on its first cell."""
        self.position = self.start
        self.previous = self.start

    def get_exact_position(self) -> tuple[float, float]:
        """Get the position between the previous and the current cell.

        Returns:
            The (x, y) position in cells, with decimals.
        """
        progress = self.tick / self.frames
        old_x, old_y = self.previous
        x, y = self.position
        return (old_x + (x - old_x) * progress,
                old_y + (y - old_y) * progress)
