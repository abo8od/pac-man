"""Clickable buttons and what they do."""

from enum import Enum, auto

import pygame

from ui.assets import Assets


class Action(Enum):
    """What the player asks for by clicking a button."""

    # Menus
    PLAY = auto()
    INSTRUCTIONS = auto()
    HIGHSCORES = auto()
    EXIT = auto()
    MENU = auto()
    RESUME = auto()
    SAVE_SCORE = auto()

    # Cheats
    SKIP_LEVEL = auto()
    EXTRA_LIFE = auto()
    FREEZE_GHOSTS = auto()
    INVINCIBLE = auto()
    PAUSE_TIMER = auto()
    SPEED_BOOST = auto()


class Button:
    """A black area with a glowing border image and a label."""

    def __init__(self, area: pygame.Rect, image: pygame.Surface,
                 label: pygame.Surface, label_x: int,
                 action: Action) -> None:
        """Create a button.

        Args:
            area: The part that can be clicked.
            image: The border, centered on the area.
            label: The text, already drawn.
            label_x: Left side of the text, in pixels.
            action: What a click means.
        """
        self.area = area
        self.image = image
        self.label = label
        self.label_x = label_x
        self.action = action

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the button.

        Args:
            screen: The game window.
        """
        pygame.draw.rect(screen, "black", self.area, border_radius=50)
        screen.blit(self.image, self.image.get_rect(center=self.area.center))
        screen.blit(self.label, (self.label_x, self.area.top + 11))


def create_menu_button(assets: Assets, center_x: int, top: int, text: str,
                       action: Action) -> Button:
    """Create a yellow button with a centered label.

    Args:
        assets: The loaded images and fonts.
        center_x: Middle of the button.
        top: Top of the button.
        text: The label.
        action: What a click means.

    Returns:
        The button.
    """
    area = pygame.Rect(center_x - 162, top, 324, 56)
    label = assets.menu_font.render(text, True, "white")
    label_x = center_x - label.get_width() // 2
    return Button(area, assets.yellow_button, label, label_x, action)


def create_cheat_button(assets: Assets, left: int, top: int, text: str,
                        action: Action) -> Button:
    """Create a purple button with a label on its left side.

    Args:
        assets: The loaded images and fonts.
        left: Left side of the button.
        top: Top of the button.
        text: The label.
        action: What a click means.

    Returns:
        The button.
    """
    area = pygame.Rect(left, top, 364, 56)
    label = assets.menu_font.render(text, True, "white")
    return Button(area, assets.purple_button, label, left + 30, action)


def find_action(buttons: list[Button],
                click: tuple[int, int]) -> Action | None:
    """Find which button was clicked.

    Args:
        buttons: The buttons on the screen.
        click: Mouse position.

    Returns:
        The action of the button, or None if the click is outside.
    """
    for button in buttons:
        if button.area.collidepoint(click):
            return button.action
    return None
