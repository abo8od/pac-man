"""Clickable buttons and what they do."""

from enum import Enum, auto

import pygame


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
                 font: pygame.font.Font, text: str, action: Action,
                 margin: int | None = None) -> None:
        """Create a button.

        Args:
            area: The part that can be clicked.
            image: The border, centered on the area.
            font: Font of the label.
            text: The label.
            action: What a click means.
            margin: Space on the left of the label. None centers it.
        """
        self.area = area
        self.image = image
        self.action = action
        self.label = font.render(text, True, "white")
        if margin is None:
            self.label_x = area.centerx - self.label.get_width() // 2
        else:
            self.label_x = area.left + margin

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the button.

        Args:
            screen: The game window.
        """
        pygame.draw.rect(screen, "black", self.area, border_radius=50)
        screen.blit(self.image, self.image.get_rect(center=self.area.center))
        screen.blit(self.label, (self.label_x, self.area.top + 11))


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
