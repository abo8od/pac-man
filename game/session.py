"""One run of the game, from level 1 to victory or game over."""

from enum import Enum, auto
from typing import Any

from entities.ghost import create_ghosts
from entities.player import Player
from game.collisions import eat_pacgums, touch_ghosts
from game.settings import FPS, LEVELS
from maze.builder import build_maze, get_level_seed
from maze.pacgums import Pacgum, place_pacgums
from ui.buttons import Action


class Status(Enum):
    """Where the run is at."""

    PLAYING = auto()
    WON = auto()
    LOST = auto()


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
        self.timer_tick = 0
        # What was eaten in the last frame, to play the sounds
        self.eaten_pacgum: Pacgum | None = None
        self.ate_ghost = False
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

    def update(self) -> None:
        """Play one frame."""
        self.ate_ghost = False
        self.move_everyone()
        self.eaten_pacgum = eat_pacgums(self.player, self.pacgums,
                                        self.ghosts)
        if all(pacgum.eaten for pacgum in self.pacgums):
            self.next_level()
            return

        self.ate_ghost = touch_ghosts(self.player, self.ghosts,
                                      self.config["points_per_ghost"],
                                      Action.INVINCIBLE in self.cheats)
        self.update_timer()
        if self.player.lives <= 0 or self.time_left <= 0:
            self.status = Status.LOST

    def move_everyone(self) -> None:
        """Move the ghosts, then the player."""
        for ghost in self.ghosts:
            if Action.FREEZE_GHOSTS in self.cheats:
                ghost.freeze()
            else:
                ghost.update(self.player.position)

        self.player.update(Action.SPEED_BOOST in self.cheats)

    def update_timer(self) -> None:
        """Remove one second every FPS frames."""
        self.timer_tick += 1
        if self.timer_tick == FPS:
            self.timer_tick = 0
            if Action.PAUSE_TIMER not in self.cheats:
                self.time_left -= 1
