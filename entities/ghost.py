"""The ghosts: chase, run away, go home and respawn."""

import math
import random
from collections import deque
from enum import Enum

from entities.entity import (DIRECTIONS, Cell, Entity, get_next_cell,
                             next_tick)
from game.settings import EYES_FRAMES, FPS, GHOST_FRAMES
from maze.builder import Grid
from maze.pacgums import get_corners


class GhostState(Enum):
    """What a ghost is doing."""

    CHASING = "chasing"
    ESCAPING = "escaping"  # blue, can be eaten
    GOING_HOME = "going home"  # eaten, only eyes, running to its corner
    RESPAWNING = "respawning"  # eyes waiting in the corner


class Ghost(Entity):
    """A ghost that moves by itself.

    A hunter follows the shortest path to the player. The others move
    at random. All of them run away when they are edible.
    """

    def __init__(self, grid: Grid, start: Cell, is_hunter: bool,
                 level: int) -> None:
        """Place the ghost in its corner.

        Args:
            grid: The maze.
            start: Its corner.
            is_hunter: True to follow the player.
            level: Higher levels give shorter timers.
        """
        super().__init__(grid, start)
        self.is_hunter = is_hunter
        self.state = GhostState.CHASING
        # Frames since the state changed. They stop during the pause.
        self.state_frames = 0

        # Frames spent on the current move, and frames it needs
        self.tick = 0
        self.frames = GHOST_FRAMES

        # Timers in seconds
        self.edible_time = max(5, 10 - level * 0.5)
        self.respawn_time = max(1, (4 if is_hunter else 8) - level * 0.5)

    def get_progress(self) -> float:
        """Get how far the ghost is between two cells.

        Returns:
            From 0 to 1.
        """
        return self.tick / self.frames

    def is_eaten(self) -> bool:
        """Check if only the eyes are left.

        Returns:
            True until the ghost is back to life.
        """
        return self.state in (GhostState.GOING_HOME, GhostState.RESPAWNING)

    def update(self, player_cell: Cell) -> None:
        """Play one frame. A new turn starts when the last move is over.

        Args:
            player_cell: Where the player is.
        """
        self.state_frames += 1
        self.tick = next_tick(self.tick, self.frames)
        if self.tick == 1:
            self.play_turn(player_cell)

    def play_turn(self, player_cell: Cell) -> None:
        """Check the timers, then move.

        Args:
            player_cell: Where the player is.
        """
        seconds = self.state_frames / FPS
        is_back = (self.state == GhostState.RESPAWNING
                   and seconds >= self.respawn_time)
        is_brave = (self.state == GhostState.ESCAPING
                    and seconds >= self.edible_time)
        if is_back or is_brave:
            self.state = GhostState.CHASING

        # Always move after a change, or the last step is drawn again
        if self.state == GhostState.CHASING:
            self.chase(player_cell)
        elif self.state == GhostState.ESCAPING:
            self.run_away(player_cell)
        elif self.state == GhostState.GOING_HOME:
            self.go_home()

    def make_edible(self) -> None:
        """Turn blue, unless the ghost is already eaten."""
        if not self.is_eaten():
            self.state = GhostState.ESCAPING
            self.state_frames = 0

    def reset(self) -> None:
        """Start again from the corner, as at the start of a level."""
        self.go_to_start()
        self.state = GhostState.CHASING
        self.tick = 0
        self.frames = GHOST_FRAMES

    def get_eaten(self) -> None:
        """Become a pair of eyes, faster than a normal ghost."""
        self.state = GhostState.GOING_HOME
        # Finish the current move at the new speed, from the same place
        self.tick = math.ceil(self.get_progress() * EYES_FRAMES)
        self.frames = EYES_FRAMES

    def go_home(self) -> None:
        """Take one step to the corner, or start waiting if it is there."""
        self.previous = self.position
        if self.position == self.start:
            self.state = GhostState.RESPAWNING
            self.state_frames = 0
            self.frames = GHOST_FRAMES
        else:
            self.position = self.find_step_to(self.start)

    def freeze(self) -> None:
        """Stay still on the current cell (cheat mode)."""
        self.previous = self.position

    def get_open_cells(self, cell: Cell) -> list[Cell]:
        """List the cells next to this one with no wall between.

        Args:
            cell: Any open cell of the maze.

        Returns:
            From 1 to 4 cells.
        """
        cells = [get_next_cell(self.grid, cell, direction)
                 for direction in DIRECTIONS]
        return [next_cell for next_cell in cells if next_cell]

    def chase(self, player_cell: Cell) -> None:
        """Move toward the player, or at random if not a hunter.

        Args:
            player_cell: Where the player is.
        """
        last_cell = self.previous
        self.previous = self.position
        if self.position == player_cell:
            return
        if self.is_hunter:
            self.position = self.find_step_to(player_cell)
        else:
            cells = self.get_open_cells(self.position)
            if len(cells) > 1 and last_cell in cells:
                cells.remove(last_cell)  # do not turn straight back
            self.position = random.choice(cells)

    def find_step_to(self, target: Cell) -> Cell:
        """Find the first step of the shortest path (breadth-first search).

        The search spreads from the ghost one step at a time, so the
        first path that reaches the target is the shortest.

        Args:
            target: The cell to reach.

        Returns:
            The next cell to move to.
        """
        visited = {self.position}
        # Each item: (cell reached, first step taken to get there)
        queue: deque[tuple[Cell, Cell]] = deque()
        for cell in self.get_open_cells(self.position):
            visited.add(cell)
            queue.append((cell, cell))

        while queue:
            cell, first_step = queue.popleft()
            if cell == target:
                return first_step
            for next_cell in self.get_open_cells(cell):
                if next_cell not in visited:
                    visited.add(next_cell)
                    queue.append((next_cell, first_step))
        return self.position

    def run_away(self, player_cell: Cell) -> None:
        """Move to the open cell farthest from the player.

        Args:
            player_cell: Where the player is.
        """
        self.previous = self.position
        x, y = player_cell
        self.position = max(
            self.get_open_cells(self.position),
            key=lambda cell: abs(cell[0] - x) + abs(cell[1] - y))


def create_ghosts(grid: Grid, level: int) -> list[Ghost]:
    """Create the 4 ghosts, one in each corner.

    Args:
        grid: The maze.
        level: Up to level 5 there is one hunter, then two.

    Returns:
        The ghosts of the level.
    """
    hunters = 1 if level <= 5 else 2
    return [Ghost(grid, corner, index < hunters, level)
            for index, corner in enumerate(get_corners(grid))]
