"""Pacgums, super-pacgums and where they go in the maze."""

import random

from maze.builder import SOLID, Grid


class Pacgum:
    """A small dot that gives points when eaten."""

    def __init__(self, position: tuple[int, int], points: int) -> None:
        """Create a pacgum.

        Args:
            position: Its (x, y) cell.
            points: Points it gives.
        """
        self.position = position
        self.points = points
        self.eaten = False

    def eat(self) -> int:
        """Mark the pacgum as eaten.

        Returns:
            The points earned.
        """
        self.eaten = True
        return self.points


class SuperPacgum(Pacgum):
    """A corner pacgum that also makes ghosts edible."""


def get_corners(grid: Grid) -> list[tuple[int, int]]:
    """List the 4 corner cells of a maze.

    Args:
        grid: The maze.

    Returns:
        The (x, y) cell of each corner.
    """
    right, bottom = len(grid[0]) - 1, len(grid) - 1
    return [(0, 0), (right, 0), (0, bottom), (right, bottom)]


def place_pacgums(grid: Grid, count: int, points: int,
                  super_points: int) -> list[Pacgum]:
    """Put pacgums in random corridors and a super-pacgum in each corner.

    Args:
        grid: The maze.
        count: How many pacgums to place. If there are fewer free
            cells than this, every free cell gets one.
        points: Points of a pacgum.
        super_points: Points of a super-pacgum.

    Returns:
        All the pacgums of the level.
    """
    corners = get_corners(grid)
    cells = [
        (x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell != SOLID and (x, y) not in corners
    ]
    if count > len(cells):
        print(f"Config warning: only {len(cells)} pacgums fit in the maze, "
              f"not {count}. Using {len(cells)}.")
        count = len(cells)
    cells = random.sample(cells, count)

    pacgums = [Pacgum(cell, points) for cell in cells]
    pacgums += [SuperPacgum(corner, super_points) for corner in corners]
    return pacgums
