"""Play the sounds of the game. Without sound, the game still works."""

import os

import pygame

from game.settings import GHOST_VOLUME, PACGUM_VOLUME, SUPER_PACGUM_VOLUME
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
    """The sounds of the game. Only one plays at a time."""

    def __init__(self) -> None:
        """Load the sounds, or stay silent if there is no speaker."""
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
        """Play the ghost sound now, even if another sound is playing."""
        if self.ghost:
            pygame.mixer.Channel(0).play(self.ghost)

    def play_super_pacgum(self) -> None:
        """Play the super-pacgum sound now, like the ghost sound."""
        if self.super_pacgum:
            pygame.mixer.Channel(0).play(self.super_pacgum)

    def play_pacgum(self) -> None:
        """Play the pacgum sound, unless another sound is playing.

        A pacgum is eaten every 0.2 seconds, much faster than the sound.
        """
        if self.pacgum and not pygame.mixer.Channel(0).get_busy():
            pygame.mixer.Channel(0).play(self.pacgum)
