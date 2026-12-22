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


def next_tick(tick: int, last: int) -> int:
    """Count frames from 1 to last, then start again at 1.

    Args:
        tick: Current count.
        last: Number of frames in the cycle.

    Returns:
        The next count.
    """
    return 1 if tick >= last else tick + 1


class Entity:
    """Something that moves in the maze, one cell at a time."""

    def __init__(self, grid: Grid, start: Cell) -> None:
        """Place the entity in the maze.

        Args:
            grid: The maze.
            start: Its first cell, where it also respawns.
        """
        self.grid = grid
        self.start = start
        self.position = start
        # The cell it comes from, used to slide between two cells
        self.previous = start

    def go_to_start(self) -> None:
        """Put the entity back on its first cell."""
        self.position = self.start
        self.previous = self.start

    def get_exact_position(self, progress: float) -> tuple[float, float]:
        """Get the position between the previous and the current cell.

        Args:
            progress: 0 is the previous cell, 1 is the current one.

        Returns:
            The (x, y) position in cells, with decimals.
        """
        old_x, old_y = self.previous
        x, y = self.position
        return (old_x + (x - old_x) * progress,
                old_y + (y - old_y) * progress)
