"""What happens when the player touches a pacgum or a ghost."""

from entities.ghost import Ghost, GhostState
from entities.player import Player
from game.settings import TOUCH_DISTANCE
from maze.pacgums import Pacgum, SuperPacgum

Position = tuple[float, float]


def eat_pacgums(player: Player, position: Position, pacgums: list[Pacgum],
                ghosts: list[Ghost]) -> None:
    """Eat the pacgum under the player, once it is fully on the cell.

    Args:
        player: The player, who earns the points.
        position: Exact position of the player.
        pacgums: The pacgums of the level.
        ghosts: They become edible if it is a super-pacgum.
    """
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


def touch_ghosts(player: Player, position: Position, ghosts: list[Ghost],
                 ghost_points: int, is_invincible: bool) -> None:
    """Eat the blue ghosts that touch the player, or lose a life.

    After a lost life, all the ghosts go back to their corners.

    Args:
        player: The player.
        position: Exact position of the player.
        ghosts: The ghosts.
        ghost_points: Points for an eaten ghost.
        is_invincible: True if ghosts cannot hurt the player.
    """
    for ghost in ghosts:
        ghost_position = ghost.get_exact_position(ghost.get_progress())
        if not is_touching(position, ghost_position):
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
