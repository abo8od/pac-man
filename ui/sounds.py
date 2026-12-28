"""Play the sounds of the game. Without sound, the game still works."""

import os

import pygame

from game.settings import (FADE_TIME, GHOST_VOLUME, PACGUM_VOLUME,
                           SUPER_PACGUM_VOLUME)
from storage.paths import resource_path


def load_sound(name: str, volume: float) -> pygame.mixer.Sound | None:
    """Load one sound.

    Args:
        name: File name inside assets/sounds.
        volume: From 0.0 (silent) to 1.0 (as recorded).

    Returns:
        The sound, or None with a warning if it cannot be loaded.
    """
    path = resource_path(os.path.join("assets", "sounds", name))
    try:
        sound = pygame.mixer.Sound(path)
    except (OSError, pygame.error) as error:
        print(f"Warning: cannot load sound '{path}': {error}")
        return None
    sound.set_volume(volume)
    return sound


class Sounds:
    """The sounds of the game. A new one replaces the current one."""

    def __init__(self) -> None:
        """Load the sounds, or stay silent if there is no speaker."""
        self.channel = 0  # the one in use, 0 or 1
        self.ghost: pygame.mixer.Sound | None = None
        self.pacgum: pygame.mixer.Sound | None = None
        self.super_pacgum: pygame.mixer.Sound | None = None
        # pygame.init() starts the mixer, if the computer has a sound device
        if not pygame.mixer.get_init():
            print("Warning: no sound device, the game is silent")
            return
        self.ghost = load_sound("eat_ghost.mp3", GHOST_VOLUME)
        self.pacgum = load_sound("eat_pacgum.mp3", PACGUM_VOLUME)
        self.super_pacgum = load_sound("eat_super_pacgum.mp3",
                                       SUPER_PACGUM_VOLUME)

    def play_ghost(self) -> None:
        """Play the ghost sound."""
        self.play(self.ghost)

    def play_super_pacgum(self) -> None:
        """Play the super-pacgum sound."""
        self.play(self.super_pacgum)

    def play_pacgum(self) -> None:
        """Play the pacgum sound."""
        self.play(self.pacgum)

    def play(self, sound: pygame.mixer.Sound | None) -> None:
        """Stop the current sound and start a new one.

        A sound cut at once makes a click. So the old one fades out very
        quickly, while the new one starts on the other channel.

        Args:
            sound: The sound to play, or None to do nothing.
        """
        if sound:
            pygame.mixer.Channel(self.channel).fadeout(FADE_TIME)
            self.channel = 1 - self.channel
            pygame.mixer.Channel(self.channel).play(sound)
