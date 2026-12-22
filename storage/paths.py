"""Find files both from source and from a packaged build."""

import os
import sys

# Project root: the parent of the storage/ folder
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resource_path(relative_path: str) -> str:
    """Get the path of a read-only file, such as an image.

    Args:
        relative_path: Path from the project root.

    Returns:
        The full path, inside the bundle when packaged.
    """
    base_dir = getattr(sys, "_MEIPASS", PROJECT_DIR)
    return os.path.join(base_dir, relative_path)


def writable_path(filename: str) -> str:
    """Get the path of a file the game writes, such as highscores.

    Args:
        filename: Name of the file.

    Returns:
        The full path, next to the executable when packaged.
    """
    if getattr(sys, "frozen", False):
        return os.path.join(os.path.dirname(sys.executable), filename)
    return os.path.join(PROJECT_DIR, filename)
