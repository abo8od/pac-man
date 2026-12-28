"""Draw a level: maze, pacgums, player and ghosts."""

import pygame

from entities.ghost import Ghost, GhostState
from entities.player import Player
from game.settings import CELL_SIZE, SCREEN_HEIGHT, SCREEN_WIDTH
from maze.builder import SOLID, Grid
from maze.pacgums import Pacgum, SuperPacgum
from ui.assets import Assets

# The walls are drawn 3 times, thinner each time, to look carved:
# dark edge, sandstone, light line. Each one is (color, half thickness).
WALL_LAYERS = [((74, 34, 20), 5), ((190, 108, 68), 3), ((238, 178, 126), 1)]
FLOOR_COLOR = (24, 13, 10)
SPRITE_MARGIN = 5  # space between a cell's edge and its 30-pixel image
MAZE_TOP = SCREEN_HEIGHT // 2 - 300


class LevelRenderer:
    """Draws one level, centered on the screen."""

    def __init__(self, screen: pygame.Surface, assets: Assets,
                 grid: Grid) -> None:
        """Prepare the drawing of a level.

        Args:
            screen: The game window.
            assets: The loaded images.
            grid: The maze of the level.
        """
        self.screen = screen
        self.assets = assets
        self.grid = grid
        self.left = SCREEN_WIDTH // 2 - len(grid[0]) * CELL_SIZE // 2

    def to_pixels(self, x: float, y: float) -> tuple[float, float]:
        """Convert a maze position to a screen position.

        Args:
            x: Column in the maze, decimals allowed.
            y: Row in the maze, decimals allowed.

        Returns:
            The top-left corner of that cell, in pixels.
        """
        return self.left + x * CELL_SIZE, MAZE_TOP + y * CELL_SIZE

    def draw(self, pacgums: list[Pacgum], player: Player,
             ghosts: list[Ghost]) -> None:
        """Draw the whole level.

        Args:
            pacgums: The pacgums of the level.
            player: The player.
            ghosts: The ghosts.
        """
        self.draw_maze()
        self.draw_pacgums(pacgums)
        self.draw_player(player)
        self.draw_ghosts(ghosts)

    def draw_maze(self) -> None:
        """Draw the floor, the stone blocks of the "42", then the walls."""
        width = len(self.grid[0]) * CELL_SIZE
        height = len(self.grid) * CELL_SIZE
        pygame.draw.rect(self.screen, FLOOR_COLOR,
                         (self.left, MAZE_TOP, width, height))

        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell == SOLID:
                    self.screen.blit(self.assets.stone, self.to_pixels(x, y))

        # One layer at a time, so the walls join without a seam
        for color, half in WALL_LAYERS:
            for y, row in enumerate(self.grid):
                for x, cell in enumerate(row):
                    self.draw_walls(x, y, cell, color, half)

    def draw_walls(self, x: int, y: int, cell: int,
                   color: tuple[int, int, int], half: int) -> None:
        """Draw one layer of the walls around a cell.

        Args:
            x: Column of the cell.
            y: Row of the cell.
            cell: Its wall number.
            color: Color of the layer.
            half: Half of its thickness, in pixels.
        """
        left, top = self.to_pixels(x, y)
        left, top = left - half, top - half
        thick, long = 2 * half, CELL_SIZE + 2 * half
        if cell & 1:
            pygame.draw.rect(self.screen, color, (left, top, long, thick))
        if cell & 2:
            pygame.draw.rect(self.screen, color,
                             (left + CELL_SIZE, top, thick, long))
        if cell & 4:
            pygame.draw.rect(self.screen, color,
                             (left, top + CELL_SIZE, long, thick))
        if cell & 8:
            pygame.draw.rect(self.screen, color, (left, top, thick, long))

    def draw_pacgums(self, pacgums: list[Pacgum]) -> None:
        """Draw the pacgums not eaten yet, super-pacgums larger.

        Args:
            pacgums: The pacgums of the level.
        """
        for pacgum in pacgums:
            if not pacgum.eaten:
                image = (self.assets.super_pacgum
                         if isinstance(pacgum, SuperPacgum)
                         else self.assets.pacgum)
                left, top = self.to_pixels(*pacgum.position)
                self.screen.blit(
                    image, (left + (CELL_SIZE - image.get_width()) // 2,
                            top + (CELL_SIZE - image.get_height()) // 2))

    def draw_player(self, player: Player) -> None:
        """Draw the player, facing the way it moves.

        Args:
            player: The player.
        """
        if player.direction:
            image = self.assets.player[player.direction][player.frame]
        else:
            image = self.assets.player["L"][0]
        self.draw_sprite(image, player.get_exact_position())

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        """Draw the ghosts. An eaten ghost is only a pair of eyes.

        Args:
            ghosts: The ghosts, in the order of their images.
        """
        for ghost, image in zip(ghosts, self.assets.ghosts):
            if ghost.state == GhostState.ESCAPING:
                image = self.assets.blue_ghost
            elif ghost.is_eaten():
                image = self.assets.eyes
            self.draw_sprite(image, ghost.get_exact_position())

    def draw_sprite(self, image: pygame.Surface,
                    position: tuple[float, float]) -> None:
        """Draw an image inside a maze cell.

        Args:
            image: The image.
            position: Its (x, y) position in the maze.
        """
        left, top = self.to_pixels(*position)
        self.screen.blit(image, (left + SPRITE_MARGIN, top + SPRITE_MARGIN))
