"""What happens when the player touches a pacgum or a ghost."""

from entities.ghost import Ghost, GhostState
from entities.player import Player
from game.settings import TOUCH_DISTANCE
from maze.pacgums import Pacgum, SuperPacgum

Position = tuple[float, float]


def eat_pacgums(player: Player, pacgums: list[Pacgum],
                ghosts: list[Ghost]) -> None:
    """Eat the pacgum under the player, once it is fully on the cell.

    Args:
        player: The player, who earns the points.
        pacgums: The pacgums of the level.
        ghosts: They become edible if it is a super-pacgum.
    """
    position = player.get_exact_position()
    for pacgum in pacgums:
        if not pacgum.eaten and pacgum.position == position:
            player.score += pacgum.eat()
            if isinstance(pacgum, SuperPacgum):
                for ghost in ghosts:
                    ghost.make_edible()


def is_touching(first: Position, second: Position) -> bool:
    """Check that two positions are close enough to touch.

    Args:
        first: Exact position of the player.
        second: Exact position of a ghost.

    Returns:
        True if they touch.
    """
    return (abs(first[0] - second[0]) < TOUCH_DISTANCE
            and abs(first[1] - second[1]) < TOUCH_DISTANCE)


def touch_ghosts(player: Player, ghosts: list[Ghost], ghost_points: int,
                 is_invincible: bool) -> None:
    """Eat the blue ghosts that touch the player, or lose a life.

    After a lost life, all the ghosts go back to their corners.

    Args:
        player: The player.
        ghosts: The ghosts.
        ghost_points: Points for an eaten ghost.
        is_invincible: True if ghosts cannot hurt the player.
    """
    position = player.get_exact_position()
    for ghost in ghosts:
        if not is_touching(position, ghost.get_exact_position()):
            continue
        if ghost.state == GhostState.ESCAPING:
            ghost.get_eaten()
            player.score += ghost_points
        elif ghost.state == GhostState.CHASING and not is_invincible:
            player.lose_life()
            # Without this, a ghost near the middle would touch again
            for other in ghosts:
                other.reset()
            return  # only one life, even if two ghosts touch
