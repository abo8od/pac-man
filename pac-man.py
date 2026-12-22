"""Start the game: python3 pac-man.py config.json"""

import sys
from typing import Any

import pygame

from config.loader import load_config
from entities.ghost import create_ghosts
from entities.player import Player
from game.settings import FPS, LEVELS, SCREEN_HEIGHT, SCREEN_WIDTH
from maze.builder import MazeError, build_maze, get_level_seed
from maze.pacgums import place_pacgums
from ui.assets import AssetError, Assets
from ui.renderer import LevelRenderer


def show_first_level(config: dict[str, Any]) -> None:
    """Show level 1 without movement, until the window is closed.

    For now, only a preview. The game loop comes in phase 6.

    Args:
        config: The settings from the config file.
    """
    grid = build_maze(LEVELS[0], get_level_seed(0, config["seed"]))
    pacgums = place_pacgums(grid, config["pacgum"],
                            config["points_per_pacgum"],
                            config["points_per_super_pacgum"])
    player = Player(grid, config["lives"])
    ghosts = create_ghosts(grid, level=1)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pac-Man")
    assets = Assets()
    renderer = LevelRenderer(screen, assets, grid)
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return
        screen.blit(assets.background, (0, 0))
        renderer.draw(pacgums, player, ghosts, 1, 1)
        pygame.display.update()
        clock.tick(FPS)


def main() -> int:
    """Check the arguments, load the config and open the window.

    Returns:
        The exit code: 0 on success, 1 on an error.
    """
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return 1

    config = load_config(sys.argv[1])
    pygame.init()
    try:
        show_first_level(config)
    except (MazeError, AssetError, pygame.error) as error:
        print(f"Error: {error}")
        return 1
    finally:
        pygame.quit()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
