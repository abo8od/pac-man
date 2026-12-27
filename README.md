*This activity has been created as part of the 42 curriculum by aabu-hai, ahmaomar.*

# Pac-Man

## Description

A Pac-Man game written in Python with Pygame. You move through a maze, eat every pacgum, avoid 4 ghosts and try to finish 10 levels before the time or your lives run out. The mazes come from an A-Maze-ing package made by another group.

The goal of the project is to build a complete game with a clean object-oriented structure: a safe config file, saved highscores, a full set of screens, a cheat mode for reviewers and a packaged version that runs without Python.

This repository is a refactored version of our first Pac-Man. The rules are the same, but the code was reorganized and the images are new, inspired by Petra. See [project_management/](project_management/) for how it was done.

**Main features**

- 10 levels: the first maze is always the same, the others are random
- 4 ghosts that chase, run away when blue, and run home as eyes when eaten
- Score, lives, level and time always on the screen
- Pause menu, victory and game over screens, top 10 highscores
- 6 cheats to test everything quickly

## Instructions

You need Python 3.10 or later.

```bash
make install   # install pygame, flake8, mypy and the maze package
make run       # start the game with config.json
```

To use another config file, give its path. The program takes exactly one argument:

```bash
python3 pac-man.py my_config.json
```

| Command | What it does |
|---|---|
| `make debug` | Start the game in the Python debugger (pdb) |
| `make lint` | Check the code with flake8 and mypy |
| `make lint-strict` | The same with `mypy --strict` |
| `make clean` | Remove caches and builds |
| `make package` | Build the packaged game in `dist/Pac-Man` |

### Controls

| Input | Action |
|---|---|
| Arrow keys or WASD | Move |
| Esc | Pause |
| Mouse | Click the buttons |
| Letters, digits, space, then Enter | Enter your name at the end |

### Cheats

Click the buttons on the right during a level. A button is green while its cheat is on.

| Cheat | Effect |
|---|---|
| Invincibility | Ghosts cannot hurt you |
| Freeze ghosts | Ghosts stop moving |
| Speed boost | The player moves faster |
| Pause timer | The time stops |
| Add extra life | One more life |
| Skip level | Win the current level |

### Packaged game

`make package` uses PyInstaller and `Pacman.spec`. The game, `config.json` and `HOW_TO_PLAY.txt` end up in `dist/Pac-Man`. PyInstaller builds for the system it runs on, so build on Windows for Windows and on Linux for Linux.

<!-- TODO: replace the line below with the real Itch.io link -->
**Download: `TODO: add the Itch.io link here`**

## Configuration

The config file is JSON. Lines that start with `#` are comments and are ignored.

| Key | Default | Allowed values | Meaning |
|---|---|---|---|
| `highscore_filename` | `"highscores.json"` | A name ending in `.json`, not the config file | File where the highscores are saved |
| `lives` | `3` | 1 to 13 | Lives at the start |
| `pacgum` | `278` | 1 or more | Pacgums per level. If they do not all fit, the maze is filled and a warning is printed |
| `points_per_pacgum` | `10` | 0 to 10000 | Points for a pacgum |
| `points_per_super_pacgum` | `50` | 0 to 10000 | Points for a super-pacgum |
| `points_per_ghost` | `200` | 0 to 10000 | Points for a blue ghost |
| `seed` | `42` | 1 or more | Maze of the first level |
| `level_max_time` | `120` | 1 to 300 | Seconds per level |

- A missing key or a wrong type prints a warning, and the default is used.
- A number that is too small or too big prints a warning, and the nearest allowed value is used.
- A missing file or broken JSON prints an error, and all the defaults are used.
- Unknown keys are ignored.
- `seed` cannot be 0, because the maze package treats 0 as "random".

**Why 278 pacgums?** It fills the whole maze, like the original game. A 20x15 maze has 300 cells: 18 are the "42" logo and 4 are corners with a super-pacgum, so 278 are left. A full maze takes longer to clear, so each level lasts 120 seconds.

**The levels are in the code**, in `game/settings.py`: a list of 10 maze sizes, all 20x15.

## Highscore

The 10 best scores are saved in a JSON file, next to `pac-man.py` or next to the packaged program:

```json
[{"name": "Player 1", "score": 1540}]
```

- When a run ends, the player types a name: up to 10 letters, digits or spaces. The score is added, the list is sorted, and only the 10 best are kept.
- The scores are loaded when the game starts and saved when a run ends.
- A missing or broken file counts as an empty list. Bad entries are skipped with a warning.

**Why JSON?** The file is tiny, easy to read and check by hand, and Python can handle it without another dependency.

## Maze Generation

The mazes come from the `mazegenerator` package, which we use without changing it. `maze/builder.py` is the only file that calls it:

```python
MazeGenerator(size=size, perfect=False, seed=seed).maze
```

- `perfect=False` adds loops, so the player is not trapped in dead ends.
- The result is a grid of numbers from 0 to 15. Each number is 4 bits, one per wall: 1 is up, 2 is right, 4 is down, 8 is left. 15 is a solid block of the "42" logo.
- Level 1 uses the `seed` of the config. The next levels use random seeds. The package resets Python's shared `random`, so these seeds come from a separate source (`random.SystemRandom`).
- If the package is missing or fails, the game prints a message and stops cleanly.

## Implementation

- **Movement:** the player and the ghosts are always on a cell and move one cell at a time. They also remember the previous cell, so they can be drawn sliding between the two. The player needs 12 frames per cell and a ghost 30, at 60 frames per second.
- **Turning:** the last key is remembered, and the player turns as soon as that way is open.
- **Ghosts:** one ghost hunts the player up to level 5, then two. Hunters use a breadth-first search to find the shortest path. The others move at random. Blue ghosts go to the cell farthest from the player. An eaten ghost becomes a pair of eyes, runs to its corner, waits, then comes back. When the player loses a life, all the ghosts go back to their corners.
- **Collisions:** they use the exact position between two cells, so what counts is what you see.
- **Time limit:** when the time runs out, the game is over.
- **Window:** the game is drawn at 1920x1080. On a monitor of that size or smaller, it opens in full screen and pygame shrinks the picture to fit.
- **Errors:** each part handles its own errors with a clear message. `pac-man.py` catches anything unexpected, so there is never a traceback.
- **Images:** they are saved at the size they are drawn, and loaded once at startup. The player has only 3 images, all facing right. `turn_image` in `ui/assets.py` copies their pixels to new places to make the other directions.

## General Software Architecture

| Folder | Role | Main classes and functions |
|---|---|---|
| `config/` | Read and check the config file | `load_config`, `validate_config` |
| `maze/` | Build the maze, place the pacgums | `build_maze`, `Pacgum`, `SuperPacgum` |
| `entities/` | Player and ghost rules, no drawing | `Entity`, `Player`, `Ghost` |
| `game/` | One run of the game and the main loop | `App`, `Session`, `use_cheat` |
| `ui/` | Everything that is drawn | `Assets`, `LevelRenderer`, `Screen`, `Hud`, `Button` |
| `storage/` | Files and saved scores | `load_highscores`, `add_highscore` |

```mermaid
graph TD
    main[pac-man.py] --> config[config: load_config]
    main --> app[game: App]
    app --> session[game: Session]
    app --> ui[ui: screens, HUD, renderer]
    app --> scores[storage: highscores]
    session --> maze[maze: build_maze, place_pacgums]
    session --> entities[entities: Player, Ghost]
    session --> collisions[game: collisions]
    maze --> package[mazegenerator package]
```

```mermaid
classDiagram
    Entity <|-- Player
    Entity <|-- Ghost
    Pacgum <|-- SuperPacgum
    Screen <|-- MenuScreen
    Screen <|-- InstructionsScreen
    Screen <|-- HighscoresScreen
    Screen <|-- PauseScreen
    Screen <|-- EndScreen
    App --> Session
    App --> Screen
    Session --> Player
    Session --> Ghost
    Session --> Pacgum
```

`App` repeats the same steps 60 times per second: read the input, update the `Session`, draw the current screen.

## Project Management

The project was refactored in phases. Each phase had one goal and was approved before the next one started. The code was checked with flake8 and mypy, and compared with the first version of the game.

All the documents are in [project_management/](project_management/):

- [TIMELINE.md](project_management/TIMELINE.md): the plan and what really happened
- [TEAM_ORG.md](project_management/TEAM_ORG.md): who did what
- [RISK_ANALYSIS.md](project_management/RISK_ANALYSIS.md): risks and how we handle them
- [TEST_PLAN.md](project_management/TEST_PLAN.md): what to test and the results

## Resources

- [Pygame documentation](https://www.pygame.org/docs/)
- [Python json module](https://docs.python.org/3/library/json.html)
- [PyInstaller manual](https://pyinstaller.org/en/stable/)
- [PEP 8](https://peps.python.org/pep-0008/) and [PEP 257](https://peps.python.org/pep-0257/): code style and docstrings
- [Breadth-first search](https://en.wikipedia.org/wiki/Breadth-first_search): how the hunters find the player
- [The Pac-Man Dossier](https://pacman.holenet.info/): how the arcade game works

The fonts are Comfortaa and Montserrat. Their licenses are in `assets/fonts/`.

### How AI was used

**In the first version of the game**, AI tools helped with drawing positions and image sizes, with rewriting conditions to respect flake8, and with documentation templates.

**In this refactored version**, we used Claude (Anthropic), and it did a large part of the work:

- It analyzed the first version against the subject and proposed the plan in phases.
- It wrote the refactored code of every folder, starting from our first version. The config loader and validator started from our own commits in this repository.
- It wrote the scripts that compared the old and new versions, and drafted this README and the project documents.

- It cleaned and resized the new images, and made the eyes of eaten ghosts from the blue ghost.

The 3 images of the player were generated with Google Gemini.

We gave the requirements, made the choices (such as the number of pacgums, levels in the code and the eyes of eaten ghosts) and approved each phase. The commits written by Claude have "Claude" as their author.
