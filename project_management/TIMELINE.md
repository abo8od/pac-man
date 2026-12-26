# Timeline

## First version (July to August 2026)

These dates come from the git history of the first repository.

| Dates | Work |
|---|---|
| July 21 to 26 | Project skeleton, config file, first use of the maze package |
| July 28 to August 7 | Menus, first ghosts, pacgums and maze drawing |
| August 17 to 22 | Instructions screen, ghost states, highscores, lives |
| August 22 to 25 | Smooth movement, name entry, cheats, bug fixes, flake8 and mypy |
| August 25 to 26 | Ghost speed tuning, exact collisions, clean error messages |

## Refactoring (December 2026)

These dates come from the git history of this repository.

| Phase | Plan | Status | Date | Commit |
|---|---|---|---|---|
| Start | Config loader and validator | Done | Dec 16 to 17 | `c92d11f`, `4e7d857`, `54dedd3` |
| 1 | Setup and safe config | Done | Dec 22 | `65f74e2` |
| 2 | Maze and pacgums | Done | Dec 22 | `6405aca` |
| 3 | Player and ghosts | Done | Dec 22 | `8165a00` |
| 4 | Assets and drawing | Done | Dec 22 | `0266591` |
| 5 | Screens and highscores | Done | Dec 22 | `08e8b82` |
| 6 | Game loop and cheats | Done | Dec 22 | `eb7fbb7` |
| Added | Eaten ghosts run home as eyes | Done | Dec 22 | `a2de80f` |
| 7 | Packaging and documents | Done | Dec 22 | `1ea1413` |
| 8 | Bug fixes and final check | Done | Dec 23 | `bda0fd2` to `70fda66` |
| Added | New images | Done | Dec 23 | `ad2f066` |
| Added | New player, turned by the code | Done | Dec 26 | `player: new images turned in code` |

## Plan and reality

- The order of the phases did not change.
- The eyes of eaten ghosts were not in the plan. The idea came from playing the first playable version, so it was added before phase 7.
- Some old bugs were planned for phase 8 but disappeared earlier, because the new structure does not allow them. See [RISK_ANALYSIS.md](RISK_ANALYSIS.md).

- One more bug was found in phase 8: a ghost near the middle could take all the lives at once.

**TODO for the team:** add the date of the Itch.io upload and of the defense.
