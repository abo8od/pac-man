"""The menu, instructions, highscores, pause and end screens."""

import pygame

from game.settings import SCREEN_HEIGHT, SCREEN_WIDTH
from storage.highscores import Highscore
from ui.assets import Assets
from ui.buttons import Action, Button

CENTER_X = SCREEN_WIDTH // 2
CENTER_Y = SCREEN_HEIGHT // 2

RULES = [
    "- Eat all pacgums to clear the level; clear every level to win",
    "- Touching a chasing ghost costs a life; 0 lives is game over",
    "- Super-pacgums in the 4 corners make ghosts edible for a while",
    "- Eat an edible (blue) ghost for bonus points",
    "- Each level is timed; running out of time ends the game",
    "- Score, lives, level and time are shown at the top of the screen",
    "- Press ESC to pause, save your score or go back to the menu",
    "- When the game ends, enter your name to save your highscore",
    "- Cheat panel (right side in game) lets reviewers test features",
    "- Lives, scoring, timer and pacgums are set in the config file"
]

# Colors of the best scores. The next ones are white.
RANK_COLORS = ["red", "orange", "orange", "yellow", "yellow"]


class Screen:
    """What all the screens share: a background and buttons."""

    def __init__(self, screen: pygame.Surface, assets: Assets,
                 buttons: list[tuple[int, str, Action]]) -> None:
        """Create the buttons of the screen.

        Args:
            screen: The game window.
            assets: The loaded images and fonts.
            buttons: The (top, label, action) of each button.
        """
        self.screen = screen
        self.assets = assets
        self.buttons = [
            Button(pygame.Rect(CENTER_X - 162, top, 324, 56),
                   assets.yellow_button, assets.menu_font, text, action)
            for top, text, action in buttons
        ]

    def draw_base(self, has_panel: bool = False) -> None:
        """Draw the background and the buttons.

        Args:
            has_panel: True to add a dark panel, so texts are readable.
        """
        self.screen.blit(self.assets.background, (0, 0))
        if has_panel:
            self.screen.blit(self.assets.panel, (CENTER_X - 405, 30))
        for button in self.buttons:
            button.draw(self.screen)

    def draw_text(self, text: str, font: pygame.font.Font, color: str,
                  left: int, top: int) -> None:
        """Draw a line of text.

        Args:
            text: The text.
            font: Its font.
            color: Its color.
            left: Left side, in pixels.
            top: Top, in pixels.
        """
        self.screen.blit(font.render(text, True, color), (left, top))

    def draw_centered(self, text: str, font: pygame.font.Font, color: str,
                      top: int) -> None:
        """Draw a line of text in the middle of the screen.

        Args:
            text: The text.
            font: Its font.
            color: Its color.
            top: Top, in pixels.
        """
        left = CENTER_X - font.size(text)[0] // 2
        self.draw_text(text, font, color, left, top)


class MenuScreen(Screen):
    """The main menu."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Create the menu buttons."""
        super().__init__(screen, assets, [
            (CENTER_Y + 10, "PLAY", Action.PLAY),
            (CENTER_Y + 100, "INSTRUCTIONS", Action.INSTRUCTIONS),
            (CENTER_Y + 190, "HIGH SCORES", Action.HIGHSCORES),
            (CENTER_Y + 280, "EXIT", Action.EXIT)
        ])

    def draw(self) -> None:
        """Draw the logo and the buttons."""
        self.draw_base()
        self.screen.blit(self.assets.logo, (CENTER_X - 250, CENTER_Y - 500))


class InstructionsScreen(Screen):
    """The rules and the controls."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Create the back button."""
        super().__init__(screen, assets, [
            (CENTER_Y + 257, "Back to Menu", Action.MENU)
        ])

    def draw(self) -> None:
        """Draw the rules, then the arrow keys."""
        self.draw_base(has_panel=True)
        font = self.assets.rules_font
        for i, rule in enumerate(RULES):
            self.draw_text(rule, font, "white",
                           CENTER_X - 385, CENTER_Y - 480 + i * 46)
        self.screen.blit(self.assets.arrows, (CENTER_X - 330, CENTER_Y + 5))
        self.draw_text("Move with the arrow keys or W A S D", font, "white",
                       CENTER_X - 150, CENTER_Y + 65)


class HighscoresScreen(Screen):
    """The 10 best scores."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Create the back button."""
        super().__init__(screen, assets, [
            (CENTER_Y + 280, "Back to Menu", Action.MENU)
        ])

    def draw(self, scores: list[Highscore]) -> None:
        """Draw the table.

        Args:
            scores: The scores, highest first.
        """
        self.draw_base(has_panel=True)
        bold = self.assets.name_font
        self.draw_centered("TOP 10 PLAYERS", bold, "green", CENTER_Y - 500)
        self.draw_text("SCORE", bold, "green", CENTER_X - 180, CENTER_Y - 400)
        self.draw_text("NAME", bold, "green", CENTER_X + 140, CENTER_Y - 400)

        for i, (name, score) in enumerate(scores):
            color = RANK_COLORS[i] if i < len(RANK_COLORS) else "white"
            top = CENTER_Y - 300 + i * 50
            self.draw_text(str(i + 1), bold, color, CENTER_X - 350, top)
            self.draw_text(str(score), self.assets.menu_font, color,
                           CENTER_X - 180, top)
            self.draw_text(name, bold, color, CENTER_X + 140, top)


class PauseScreen(Screen):
    """The pause menu."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Create the pause buttons."""
        super().__init__(screen, assets, [
            (CENTER_Y + 110, "Continue", Action.RESUME),
            (CENTER_Y + 200, "Save and Quit", Action.SAVE_SCORE),
            (CENTER_Y + 290, "Main Menu", Action.MENU)
        ])

    def draw(self) -> None:
        """Draw the picture and the buttons."""
        self.draw_base()
        self.screen.blit(self.assets.pause_image,
                         (CENTER_X - 270, CENTER_Y - 500))


class EndScreen(Screen):
    """Game over or victory, where the player enters a name."""

    def __init__(self, screen: pygame.Surface, assets: Assets) -> None:
        """Start the animation. This screen has no button."""
        super().__init__(screen, assets, [])
        self.tick = 0

    def draw(self, name: str, score: int, has_won: bool) -> None:
        """Draw the result, the score and the name box.

        Args:
            name: What the player typed so far.
            score: Final score.
            has_won: True for the victory screen.
        """
        self.draw_base(has_panel=True)
        if has_won:
            self.screen.blit(self.assets.you_win,
                             (CENTER_X - 380, CENTER_Y - 650))
        else:
            self.screen.blit(self.assets.game_over,
                             (CENTER_X - 350, CENTER_Y - 650))
        self.draw_centered(f"final score: {score}", self.assets.level_font,
                           "yellow", CENTER_Y - 90)
        self.draw_animation()
        self.draw_name_box(name)

    def draw_animation(self) -> None:
        """Draw the dancing ghosts, changing image every 3 frames."""
        frames = self.assets.end_animation
        self.screen.blit(frames[self.tick // 3 % len(frames)],
                         (CENTER_X - 250, CENTER_Y + 170))
        self.tick += 1

    def draw_name_box(self, name: str) -> None:
        """Draw the typed name in a box, or a hint if it is empty.

        Args:
            name: What the player typed so far.
        """
        font = self.assets.name_font
        if name:
            self.draw_centered("press enter", font, "white", CENTER_Y + 80)
        text, color = (name, "white") if name else ("enter your name", "grey")
        width = font.size(text)[0] + 40
        box = (CENTER_X - width // 2, CENTER_Y + 14, width, 50)
        pygame.draw.rect(self.screen, "yellow", box, 2)
        self.draw_centered(text, font, color, CENTER_Y + 20)
