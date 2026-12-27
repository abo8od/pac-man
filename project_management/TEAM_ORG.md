# Team Organization

Team: **aabu-hai** (formerly `aalrousa`) and **ahmaomar** (formerly `ybarakat`).

Our 42 usernames changed after a system update. The history of the first repository still shows the old names.

## First version

This table was made from the git history of the first repository. It uses the names found there: "Yazeed" is `ybarakat`, and `aalrousa` committed as `rsn026`.

| File | Commits by | Role |
|---|---|---|
| `game.py` | Yazeed (9) | Main loop, events, states |
| `displays.py` | Yazeed (8), aalrousa (1) | Menus and HUD |
| `maze_pacgum.py` | Yazeed (5), aalrousa (1) | Maze and pacgums |
| `config_parser.py` | aalrousa (3), Yazeed (1) | Config file |
| `ghost.py` | Yazeed (3), aalrousa (2) | Ghosts |
| `ghost_renderer.py` | Yazeed (3), aalrousa (1) | Ghost drawing |
| `pacman_setup.py` | Yazeed (1), aalrousa (1) | Player |
| `high_scores_config.py` | Yazeed (1) | Highscores |

- **Yazeed** worked mainly on the game loop, screens, maze, highscores and final fixes.
- **aalrousa** worked mainly on the config file and the first ghosts.

## Refactored version

| Work | Who |
|---|---|
| First config loader and validator (`c92d11f`, `4e7d857`, `54dedd3`) | Abood (GitHub `abo8od`) |
| Requirements, choices and approval of each phase | Abood (GitHub `abo8od`) |
| Refactored code, comparison scripts and draft documents | Claude (AI), as described in the [README](../README.md#how-ai-was-used) |

## How decisions were made

- The work was split into phases. Each one was explained, then approved before the next.
- Open questions were checked against the subject first. For example, the number of pacgums was chosen after counting the free cells of a 20x15 maze: first 150, then 278 to fill it.
- Bugs that did not break the subject were written down and kept for the last phase, so that the old and new versions could be compared.

## To complete by the team

- **TODO:** who did what between the two of you in the refactored version.
- **TODO:** how you communicated and shared the work.
- **TODO:** any blocking point or disagreement, and how you solved it.
