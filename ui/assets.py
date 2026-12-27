"""Load every image and font of the game, once, at startup.

The images are already saved at the size they are drawn, so nothing
is resized while the game runs.
"""

import os

import pygame

from entities.entity import DIRECTIONS
from storage.paths import resource_path

GHOST_NAMES = ["blinky", "pinky", "inky", "clyde"]

# The walking animation of the player, always facing right
PLAYER_NAMES = ["open", "half", "closed"]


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


def turn_image(image: pygame.Surface, direction: str) -> pygame.Surface:
    """Turn an image that faces right, by copying it pixel by pixel.

    Left is a mirror and not a rotation, so the head stays on top.

    Args:
        image: The image facing right.
        direction: Where it must face: "U", "R", "D" or "L".

    Returns:
        A new image facing that way.
    """
    width, height = image.get_size()
    # Up and down lay the image on its side, so the sizes are swapped
    size = (height, width) if direction in "UD" else (width, height)
    turned = pygame.Surface(size, pygame.SRCALPHA)

    for y in range(height):
        for x in range(width):
            if direction == "U":
                place = (y, width - 1 - x)
            elif direction == "D":
                place = (height - 1 - y, x)
            elif direction == "L":
                place = (width - 1 - x, y)
            else:
                place = (x, y)
            turned.set_at(place, image.get_at((x, y)))
    return turned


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
        # Player: 3 images facing right, turned for each direction
        right = [load_image(f"pac-man/{name}.png") for name in PLAYER_NAMES]
        self.player = {
            direction: [turn_image(image, direction) for image in right]
            for direction in DIRECTIONS
        }

        # Ghosts: one image each
        self.ghosts = [load_image(f"ghosts/{name}.png")
                       for name in GHOST_NAMES]
        self.blue_ghost = load_image("ghosts/blue_ghost.png")
        self.eyes = load_image("ghosts/eyes.png")

        # Maze: one block of the "42" logo
        self.stone = load_image("maze/stone.png").convert()

        # Menus and screens
        self.background = load_image("menu/game_background.png").convert()
        self.panel = load_image("menu/panel.png")
        self.logo = load_image("menu/Pac-Man-Logo.png")
        self.pause_image = load_image("menu/pac-man.png")
        self.yellow_button = load_image("menu/yellow_button.png")
        self.purple_button = load_image("menu/purple_button.png")
        self.green_button = load_image("menu/green_button.png")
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
