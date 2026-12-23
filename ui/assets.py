"""Load every image and font of the game, once, at startup.

The images are already saved at the size they are drawn, so nothing
is resized while the game runs.
"""

import os

import pygame

from entities.player import FRAME_COUNT
from storage.paths import resource_path

GHOST_NAMES = ["blinky", "pinky", "inky", "clyde"]

# Image folder of each player direction
PLAYER_FOLDERS = {
    "U": "pacman-up",
    "R": "pacman-right",
    "D": "pacman-down",
    "L": "pacman-left"
}


class AssetError(Exception):
    """An image or a font is missing or broken."""


def load_image(name: str) -> pygame.Surface:
    """Load one image.

    Args:
        name: Path inside the assets folder.

    Returns:
        The image, transparent parts included.

    Raises:
        AssetError: If the file is missing or not an image.
    """
    path = resource_path(os.path.join("assets", name))
    try:
        return pygame.image.load(path).convert_alpha()
    except (OSError, pygame.error) as error:
        raise AssetError(f"cannot load image '{path}': {error}") from error


def load_font(name: str, size: int) -> pygame.font.Font:
    """Load one font.

    Args:
        name: File name inside assets/fonts.
        size: Text size.

    Returns:
        The font.

    Raises:
        AssetError: If the file is missing or not a font.
    """
    path = resource_path(os.path.join("assets", "fonts", name))
    try:
        return pygame.font.Font(path, size)
    except (OSError, pygame.error) as error:
        raise AssetError(f"cannot load font '{path}': {error}") from error


def load_animation(folder: str) -> list[pygame.Surface]:
    """Load all the images of a folder, sorted by name.

    Args:
        folder: Path inside the assets folder.

    Returns:
        The images, in order.

    Raises:
        AssetError: If the folder is missing or has no PNG image.
    """
    path = resource_path(os.path.join("assets", folder))
    try:
        names = sorted(os.listdir(path))
    except OSError as error:
        raise AssetError(f"cannot open folder '{path}': {error}") from error

    frames = [load_image(os.path.join(folder, name))
              for name in names if name.endswith(".png")]
    if not frames:
        raise AssetError(f"no image in folder '{path}'")
    return frames


class Assets:
    """All the images and fonts. Create the game window first."""

    def __init__(self) -> None:
        """Load everything, or raise AssetError."""
        # Player: 3 images per direction. Ghosts: one image each.
        self.player = {
            direction: [load_image(f"{folder}/{number}.png")
                        for number in range(1, FRAME_COUNT + 1)]
            for direction, folder in PLAYER_FOLDERS.items()
        }
        self.ghosts = [load_image(f"ghosts/{name}.png")
                       for name in GHOST_NAMES]
        self.blue_ghost = load_image("ghosts/blue_ghost.png")
        self.eyes = load_image("ghosts/eyes.png")

        # Menus and screens
        self.background = load_image("menu/game_background.png").convert()
        self.panel = load_image("menu/panel.png")
        self.logo = load_image("menu/Pac-Man-Logo.png")
        self.pause_image = load_image("menu/pac-man.png")
        self.yellow_button = load_image("menu/yellow_button.png")
        self.purple_button = load_image("menu/purple_button.png")
        self.arrows = load_image("menu/arrows.png")
        self.heart = load_image("menu/heart.png")
        self.game_over = load_image("menu/game_over.png")
        self.you_win = load_image("menu/you_win.png")
        self.end_animation = load_animation("menu/gif")

        # Fonts
        self.menu_font = load_font("Comfortaa-Regular.otf", 30)
        self.rules_font = load_font("Comfortaa-Regular.otf", 23)
        self.name_font = load_font("Comfortaa-Bold.otf", 30)
        self.level_font = load_font("Montserrat-Bold.otf", 45)
        self.timer_font = load_font("Montserrat-Bold.otf", 40)
