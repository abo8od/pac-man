"""The game window: main loop, screens, mouse and keyboard."""

from enum import Enum, auto
from typing import Any

import pygame

from game.cheats import use_cheat
from game.session import Session, Status
from game.settings import FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from maze.pacgums import SuperPacgum
from storage.highscores import (MAX_NAME_LENGTH, add_highscore,
                                is_name_character, load_highscores)
from storage.paths import writable_path
from ui.assets import Assets
from ui.buttons import Action, Button, find_action
from ui.hud import CheatPanel, Hud
from ui.renderer import LevelRenderer
from ui.screens import (EndScreen, HighscoresScreen, InstructionsScreen,
                        MenuScreen, PauseScreen)
from ui.sounds import Sounds

# Arrow keys and WASD
MOVE_KEYS = {
    pygame.K_UP: "U", pygame.K_w: "U",
    pygame.K_RIGHT: "R", pygame.K_d: "R",
    pygame.K_DOWN: "D", pygame.K_s: "D",
    pygame.K_LEFT: "L", pygame.K_a: "L"
}


class State(Enum):
    """Which screen is shown."""

    MENU = auto()
    INSTRUCTIONS = auto()
    HIGHSCORES = auto()
    PLAYING = auto()
    PAUSED = auto()
    ENTER_NAME = auto()
    CLOSED = auto()


def open_window() -> pygame.Surface:
    """Open the window, in full screen if the monitor is too small.

    Returns:
        The surface to draw on. It is always 1920x1080: on a small
        monitor, pygame shrinks the picture and adapts the mouse.
    """
    width, height = pygame.display.get_desktop_sizes()[0]
    is_small = width <= SCREEN_WIDTH or height <= SCREEN_HEIGHT
    flags = pygame.FULLSCREEN | pygame.SCALED if is_small else 0
    return pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags)


class App:
    """Shows the right screen and reacts to the player."""

    def __init__(self, config: dict[str, Any]) -> None:
        """Open the window and load everything.

        Args:
            config: The settings from the config file.
        """
        self.config = config
        self.highscore_path = writable_path(config["highscore_filename"])
        self.screen = open_window()
        pygame.display.set_caption("Pac-Man")

        self.assets = Assets()
        self.sounds = Sounds()
        self.menu = MenuScreen(self.screen, self.assets)
        self.instructions = InstructionsScreen(self.screen, self.assets)
        self.highscores = HighscoresScreen(self.screen, self.assets)
        self.pause = PauseScreen(self.screen, self.assets)
        self.end = EndScreen(self.screen, self.assets)
        self.hud = Hud(self.screen, self.assets)
        self.cheat_panel = CheatPanel(self.screen, self.assets)

        self.state = State.MENU
        self.cheats: set[Action] = set()
        self.session = Session(config, self.cheats)
        self.scores = load_highscores(self.highscore_path)
        self.name = ""

    def run(self) -> None:
        """Repeat until the window is closed: input, update, draw."""
        clock = pygame.time.Clock()
        while self.state != State.CLOSED:
            for event in pygame.event.get():
                self.handle_event(event)
            if self.state == State.PLAYING:
                self.session.update()
                self.play_sounds()
                self.check_end()
            self.draw()
            pygame.display.update()
            clock.tick(FPS)

    def play_sounds(self) -> None:
        """Play the sound of what was just eaten. A ghost comes first."""
        if self.session.ate_ghost:
            self.sounds.play_ghost()
        elif isinstance(self.session.eaten_pacgum, SuperPacgum):
            self.sounds.play_super_pacgum()
        elif self.session.eaten_pacgum:
            self.sounds.play_pacgum()

    def check_end(self) -> None:
        """Ask for the name once the run is won or lost."""
        if self.session.status != Status.PLAYING:
            self.state = State.ENTER_NAME

    def handle_event(self, event: pygame.event.Event) -> None:
        """React to the mouse, the keyboard or the close button.

        Args:
            event: What happened.
        """
        if event.type == pygame.QUIT:
            self.state = State.CLOSED
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            action = find_action(self.get_buttons(), event.pos)
            if action:
                self.handle_action(action)
        elif event.type == pygame.KEYDOWN:
            if self.state == State.PLAYING:
                self.handle_game_key(event.key)
            elif self.state == State.ENTER_NAME:
                self.handle_name_key(event)

    def get_buttons(self) -> list[Button]:
        """List the buttons on the current screen.

        Returns:
            The buttons that can be clicked now.
        """
        buttons = {
            State.MENU: self.menu.buttons,
            State.INSTRUCTIONS: self.instructions.buttons,
            State.HIGHSCORES: self.highscores.buttons,
            State.PLAYING: self.cheat_panel.buttons,
            State.PAUSED: self.pause.buttons
        }
        return buttons.get(self.state, [])

    def handle_action(self, action: Action) -> None:
        """Do what the clicked button says.

        Args:
            action: The action of the button.
        """
        if action == Action.PLAY:
            self.cheats.clear()
            self.session = Session(self.config, self.cheats)
            self.name = ""
            self.state = State.PLAYING
        elif action == Action.INSTRUCTIONS:
            self.state = State.INSTRUCTIONS
        elif action == Action.HIGHSCORES:
            self.state = State.HIGHSCORES
        elif action == Action.EXIT:
            self.state = State.CLOSED
        elif action == Action.MENU:
            self.state = State.MENU
        elif action == Action.RESUME:
            self.state = State.PLAYING
        else:
            use_cheat(self.session, action)
            self.check_end()

    def handle_game_key(self, key: int) -> None:
        """Move the player or pause.

        Args:
            key: The pressed key.
        """
        if key in MOVE_KEYS:
            self.session.player.next_direction = MOVE_KEYS[key]
        elif key == pygame.K_ESCAPE:
            self.state = State.PAUSED

    def handle_name_key(self, event: pygame.event.Event) -> None:
        """Type the name, then save the score with Enter.

        Args:
            event: The pressed key.
        """
        if event.key == pygame.K_BACKSPACE:
            self.name = self.name[:-1]
        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if self.name:
                self.scores = add_highscore(
                    self.highscore_path, self.scores,
                    (self.name, self.session.player.score))
                self.state = State.MENU
        elif (len(self.name) < MAX_NAME_LENGTH
                and is_name_character(event.unicode)):
            self.name += event.unicode

    def draw(self) -> None:
        """Draw the current screen."""
        if self.state == State.MENU:
            self.menu.draw()
        elif self.state == State.INSTRUCTIONS:
            self.instructions.draw()
        elif self.state == State.HIGHSCORES:
            self.highscores.draw(self.scores)
        elif self.state == State.PLAYING:
            self.draw_level()
        elif self.state == State.PAUSED:
            self.pause.draw()
        elif self.state == State.ENTER_NAME:
            self.end.draw(self.name, self.session.player.score,
                          self.session.status == Status.WON)

    def draw_level(self) -> None:
        """Draw the level, the HUD and the cheats."""
        session = self.session
        self.screen.blit(self.assets.background, (0, 0))
        LevelRenderer(self.screen, self.assets, session.grid).draw(
            session.pacgums, session.player, session.ghosts)
        self.hud.draw(session.player.score, session.player.lives,
                      session.time_left, session.level_index + 1)
        self.cheat_panel.draw(self.cheats)
