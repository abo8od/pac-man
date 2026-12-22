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
from storage.highscores import load_highscores
from storage.paths import writable_path
from ui.assets import AssetError, Assets
from ui.buttons import Action, Button, find_action
from ui.hud import CheatPanel, Hud
from ui.renderer import LevelRenderer
from ui.screens import (HighscoresScreen, InstructionsScreen, MenuScreen,
                        PauseScreen)


def show_screens(config: dict[str, Any]) -> None:
    """Open the menu and let the player visit the screens.

    For now, "PLAY" only shows level 1 without movement. The game
    loop comes in phase 6.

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
    menu = MenuScreen(screen, assets)
    instructions = InstructionsScreen(screen, assets)
    highscores = HighscoresScreen(screen, assets)
    pause = PauseScreen(screen, assets)
    scores = load_highscores(writable_path(config["highscore_filename"]))
    clock = pygame.time.Clock()
    current = Action.MENU

    while current != Action.EXIT:
        buttons: list[Button] = []
        if current == Action.INSTRUCTIONS:
            instructions.draw()
            buttons = instructions.buttons
        elif current == Action.HIGHSCORES:
            highscores.draw(scores)
            buttons = highscores.buttons
        elif current in (Action.PLAY, Action.RESUME):
            screen.blit(assets.background, (0, 0))
            LevelRenderer(screen, assets, grid).draw(
                pacgums, player, ghosts, 1, 1)
            Hud(screen, assets).draw(
                player.score, player.lives, config["level_max_time"], 1)
            CheatPanel(screen, assets).draw(set())
        elif current == Action.SAVE_SCORE:
            pause.draw()
            buttons = pause.buttons
        else:
            menu.draw()
            buttons = menu.buttons
        pygame.display.update()
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if current in (Action.PLAY, Action.RESUME):
                    current = Action.SAVE_SCORE
            if event.type == pygame.MOUSEBUTTONDOWN:
                current = find_action(buttons, event.pos) or current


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
        show_screens(config)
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
