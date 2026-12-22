"""Draw a level: maze, pacgums, player and ghosts."""

import pygame

from entities.ghost import Ghost, GhostState
from entities.player import Player
from game.settings import CELL_SIZE, SCREEN_HEIGHT, SCREEN_WIDTH
from maze.builder import SOLID, Grid
from maze.pacgums import Pacgum, SuperPacgum
from ui.assets import Assets

WALL = 4  # wall thickness, in pixels
SPRITE_MARGIN = 8  # space between a cell's edge and its image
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
             ghosts: list[Ghost], player_progress: float,
             ghost_progress: float) -> None:
        """Draw the whole level.

        Args:
            pacgums: The pacgums of the level.
            player: The player.
            ghosts: The ghosts.
            player_progress: How far the player is between two cells,
                from 0 to 1.
            ghost_progress: The same for the ghosts.
        """
        self.draw_maze()
        self.draw_pacgums(pacgums)
        self.draw_player(player, player_progress)
        self.draw_ghosts(ghosts, ghost_progress)

    def draw_maze(self) -> None:
        """Draw every cell of the maze."""
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                self.draw_cell(x, y, cell)

    def draw_cell(self, x: int, y: int, cell: int) -> None:
        """Draw one cell: a blue square with its black corridor.

        Args:
            x: Column of the cell.
            y: Row of the cell.
            cell: Its wall number.
        """
        left, top = self.to_pixels(x, y)
        square = pygame.Rect(left, top, CELL_SIZE, CELL_SIZE)
        if cell == SOLID:
            pygame.draw.rect(self.screen, "grey", square)
            return

        # Leave a blue border on each side that has a wall
        up = WALL if cell & 1 else 0
        right = WALL if cell & 2 else 0
        down = WALL if cell & 4 else 0
        side = WALL if cell & 8 else 0
        pygame.draw.rect(self.screen, "dark blue", square)
        pygame.draw.rect(self.screen, "black", (
            left + WALL, top + up,
            CELL_SIZE - 2 * WALL, CELL_SIZE - up - down))
        pygame.draw.rect(self.screen, "black", (
            left + side, top + WALL,
            CELL_SIZE - side - right, CELL_SIZE - 2 * WALL))

    def draw_pacgums(self, pacgums: list[Pacgum]) -> None:
        """Draw the pacgums not eaten yet, super-pacgums larger.

        Args:
            pacgums: The pacgums of the level.
        """
        for pacgum in pacgums:
            if not pacgum.eaten:
                left, top = self.to_pixels(*pacgum.position)
                center = (left + CELL_SIZE // 2, top + CELL_SIZE // 2)
                radius = 6 if isinstance(pacgum, SuperPacgum) else 3
                pygame.draw.circle(self.screen, "yellow", center, radius)

    def draw_player(self, player: Player, progress: float) -> None:
        """Draw the player, facing the way it moves.

        Args:
            player: The player.
            progress: From 0 to 1, between its two cells.
        """
        if player.direction:
            image = self.assets.player[player.direction][player.frame]
        else:
            image = self.assets.player["L"][0]
        self.draw_sprite(image, player.get_exact_position(progress))

    def draw_ghosts(self, ghosts: list[Ghost], progress: float) -> None:
        """Draw the ghosts. An eaten ghost stays hidden until it is back.

        Args:
            ghosts: The ghosts, in the order of their images.
            progress: From 0 to 1, between their two cells.
        """
        for ghost, image in zip(ghosts, self.assets.ghosts):
            if ghost.state == GhostState.RESPAWNING:
                continue
            if ghost.state == GhostState.ESCAPING:
                image = self.assets.blue_ghost
            self.draw_sprite(image, ghost.get_exact_position(progress))

    def draw_sprite(self, image: pygame.Surface,
                    position: tuple[float, float]) -> None:
        """Draw an image inside a maze cell.

        Args:
            image: The image.
            position: Its (x, y) position in the maze.
        """
        left, top = self.to_pixels(*position)
        self.screen.blit(image, (left + SPRITE_MARGIN, top + SPRITE_MARGIN))
