"""The cheats used to test the game quickly."""

from game.session import Session
from ui.buttons import Action


def use_cheat(session: Session, action: Action) -> None:
    """Apply a cheat to the current run.

    Args:
        session: The current run.
        action: The clicked cheat.
    """
    if action == Action.SKIP_LEVEL:
        session.next_level()
    elif action == Action.EXTRA_LIFE:
        session.player.lives += 1
    elif action in session.cheats:
        session.cheats.remove(action)  # it was on: turn it off
    else:
        session.cheats.add(action)
