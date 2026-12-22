"""One run of the game, from level 1 to victory or game over."""

from enum import Enum, auto
from typing import Any

from entities.ghost import create_ghosts
from entities.player import Player
from game.collisions import eat_pacgums, touch_ghosts
from game.settings import (FPS, GHOST_FRAMES, LEVELS, PLAYER_BOOST_FRAMES,
                           PLAYER_FRAMES)
from maze.builder import build_maze, get_level_seed
from maze.pacgums import place_pacgums
from ui.buttons import Action


class Status(Enum):
    """Where the run is at."""

    PLAYING = auto()
    WON = auto()
    LOST = auto()


def next_tick(tick: int, last: int) -> int:
    """Count frames from 1 to last, then start again at 1.

    Args:
        tick: Current count.
        last: Number of frames in the cycle.

    Returns:
        The next count.
    """
    return 1 if tick >= last else tick + 1


class Session:
    """The state of a run: level, maze, player, ghosts and timer."""

    def __init__(self, config: dict[str, Any], cheats: set[Action]) -> None:
        """Start a new run at level 1.

        Args:
            config: The settings from the config file.
            cheats: The cheats that are on.
        """
        self.config = config
        self.cheats = cheats
        self.status = Status.PLAYING
        self.player_frames = PLAYER_FRAMES
        self.player_tick = 0
        self.ghost_tick = 0
        self.timer_tick = 0
        self.start_level(0, config["lives"], 0)

    def start_level(self, index: int, lives: int, score: int) -> None:
        """Build a level and put everyone in place.

        Args:
            index: Level number, starting at 0.
            lives: Lives of the player.
            score: Score of the player.
        """
        self.level_index = index
        self.time_left: int = self.config["level_max_time"]
        seed = get_level_seed(index, self.config["seed"])
        self.grid = build_maze(LEVELS[index], seed)
        self.pacgums = place_pacgums(
            self.grid, self.config["pacgum"],
            self.config["points_per_pacgum"],
            self.config["points_per_super_pacgum"])
        self.player = Player(self.grid, lives, score)
        self.ghosts = create_ghosts(self.grid, index + 1)

    def next_level(self) -> None:
        """Go to the next level with the same lives and score, or win."""
        if self.level_index + 1 >= len(LEVELS):
            self.status = Status.WON
        else:
            self.start_level(self.level_index + 1, self.player.lives,
                             self.player.score)

    def get_player_progress(self) -> float:
        """Get how far the player is between two cells.

        Returns:
            From 0 to 1.
        """
        return self.player_tick / self.player_frames

    def get_ghost_progress(self) -> float:
        """Get how far the ghosts are between two cells.

        Returns:
            From 0 to 1.
        """
        return self.ghost_tick / GHOST_FRAMES

    def update(self) -> None:
        """Play one frame."""
        self.move_everyone()
        position = self.player.get_exact_position(self.get_player_progress())

        eat_pacgums(self.player, position, self.pacgums, self.ghosts)
        if all(pacgum.eaten for pacgum in self.pacgums):
            self.next_level()
            return

        touch_ghosts(self.player, position, self.ghosts,
                     self.get_ghost_progress(),
                     self.config["points_per_ghost"],
                     Action.INVINCIBLE in self.cheats)
        self.update_timer()
        if self.player.lives <= 0 or self.time_left <= 0:
            self.status = Status.LOST

    def move_everyone(self) -> None:
        """Start a new move each time the previous one is finished."""
        self.ghost_tick = next_tick(self.ghost_tick, GHOST_FRAMES)
        for ghost in self.ghosts:
            if Action.FREEZE_GHOSTS in self.cheats:
                ghost.freeze()
            elif self.ghost_tick == 1:
                ghost.update(self.player.position)

        self.player_tick = next_tick(self.player_tick, self.player_frames)
        if self.player_tick == 1:
            # The speed only changes between two moves
            has_boost = Action.SPEED_BOOST in self.cheats
            self.player_frames = (PLAYER_BOOST_FRAMES if has_boost
                                  else PLAYER_FRAMES)
            self.player.move()

    def update_timer(self) -> None:
        """Remove one second every FPS frames."""
        self.timer_tick = next_tick(self.timer_tick, FPS)
        if self.timer_tick == FPS and Action.PAUSE_TIMER not in self.cheats:
            self.time_left -= 1
