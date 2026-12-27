"""What is drawn around the maze during a level."""

import pygame

from game.settings import SCREEN_WIDTH
from ui.assets import Assets
from ui.buttons import Action, Button

CENTER_X = SCREEN_WIDTH // 2
HUD_TOP = 40
MAX_HEARTS = 3  # more lives are shown as "+1", "+2"...

CHEAT_LEFT = CENTER_X + 520
CHEAT_TOP = 192
CHEAT_SPACING = 82
CHEATS = [
    ("INVINCIBILITY", Action.INVINCIBLE),
    ("FREEZE GHOSTS", Action.FREEZE_GHOSTS),
    ("SPEED BOOST", Action.SPEED_BOOST),
    ("PAUSE TIMER", Action.PAUSE_TIMER),
    ("ADD EXTRA LIFE", Action.EXTRA_LIFE),
    ("SKIP LEVEL", Action.SKIP_LEVEL)
]
# These two act once, so they have no on/off light
ONE_TIME_CHEATS = [Action.SKIP_LEVEL, Action.EXTRA_LIFE]


class Hud:
    """The score, lives, level and time at the top of the screen."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Prepare the HUD.

        Args:
            screen: The game window.
            assets: The loaded images and fonts.
        """
        self.screen = screen
        self.assets = assets

    def draw(self, score: int, lives: int, seconds: int, level: int) -> None:
        """Draw all the information.

        Args:
            score: Current score.
            lives: Lives left.
            seconds: Time left.
            level: Level number, starting at 1.
        """
        self.draw_text(f"score: {score}", self.assets.level_font,
                       CENTER_X - 900)
        self.draw_lives(lives)
        time_text = f"{seconds // 60:02}:{seconds % 60:02}"
        self.draw_text(time_text, self.assets.timer_font, CENTER_X - 80)
        self.draw_text(f"level: {level}", self.assets.level_font,
                       CENTER_X + 200)

    def draw_text(self, text: str, font: pygame.font.Font,
                  left: int) -> None:
        """Draw a text on a black box.

        Args:
            text: The text.
            font: Its font.
            left: Left side of the text.
        """
        image = font.render(text, True, "white")
        area = image.get_rect(left=left, centery=HUD_TOP + 25)
        box = (left - 10, HUD_TOP, area.width + 20, 50)
        pygame.draw.rect(self.screen, "black", box)
        self.screen.blit(image, area)

    def draw_lives(self, lives: int) -> None:
        """Draw up to 3 hearts, then the number of extra lives.

        Args:
            lives: Lives left.
        """
        left = CENTER_X - 360
        pygame.draw.rect(self.screen, "black", (left, HUD_TOP, 210, 50))
        for i in range(min(lives, MAX_HEARTS)):
            self.screen.blit(self.assets.heart, (left + i * 40, HUD_TOP - 5))
        if lives > MAX_HEARTS:
            extra = self.assets.name_font.render(
                f"+{lives - MAX_HEARTS}", True, "white")
            self.screen.blit(extra, (left + 145, HUD_TOP + 5))


class CheatPanel:
    """The cheat buttons, on the right of the maze."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Create the buttons.

        Args:
            screen: The game window.
            assets: The loaded images and fonts.
        """
        self.screen = screen
        self.buttons = [
            Button(pygame.Rect(CHEAT_LEFT, CHEAT_TOP + i * CHEAT_SPACING,
                               364, 56),
                   assets.purple_button, assets.menu_font, text, action,
                   margin=30)
            for i, (text, action) in enumerate(CHEATS)
        ]

    def draw(self, active: set[Action]) -> None:
        """Draw the buttons with a green or red light.

        Args:
            active: The cheats that are on.
        """
        for button in self.buttons:
            button.draw(self.screen)
            if button.action not in ONE_TIME_CHEATS:
                color = "green" if button.action in active else "red"
                light = (button.area.left + 330, button.area.centery)
                pygame.draw.circle(self.screen, color, light, 10)
