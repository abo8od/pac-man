# Acceptance Test Plan

Testing was performed throughout development using temporary scripts and manual checks. The temporary scripts are not included in the repository.

**TODO for the team:** Play each test on a real screen and write the date in the last column.

## Start and config

| Test | Expected result | Script | By hand |
|---|---|---|---|
| Run with no argument, or with 2 | Usage message, clean exit | OK | |
| Missing file, empty file, broken JSON | Error message, default settings | OK | |
| 1000 pacgums | Warning, and the maze is filled with 278 | OK | |
| Wrong type, 0 lives, unknown key | Warning for bad values, unknown key ignored | OK | |
| Rename an image, then start | Error message, no traceback | OK | |
| Rename a sound, or start without a sound device | Warning, the game runs silently | OK | |
| Uninstall the maze package, then start | Message asking to run `make install` | OK | |

## Playing

| Test | Expected result | Script | By hand |
|---|---|---|---|
| Move with arrows and with WASD | The player follows and never crosses a wall | OK | |
| Eat a pacgum, then a super-pacgum | +10, then +50 and the ghosts turn blue | OK | |
| Eat a blue ghost | +200, a funnel runs to the corner, then the ghost comes back | OK | |
| Eat pacgums, a super-pacgum, then a blue ghost | Each has its sound, and the last two replace the current sound | OK | |
| Touch a normal ghost | One life less, back to the middle, ghosts back to their corners | OK | |
| Stay still in the middle until a ghost comes | Only one life is lost each time | OK | |
| Clear a level | Next level, same score and lives | OK | |
| Start two games and compare level 2 | Level 1 is the same, level 2 is different | OK | |

## End of a run

| Test | Expected result | Script | By hand |
|---|---|---|---|
| Lose all lives | Game over screen with the final score | OK | |
| Let the time run out | Game over screen | OK | |
| Finish level 10 | Victory screen | OK | |
| Type symbols or more than 10 characters | They are refused | OK | |
| Press Enter with a name | Score saved, back to the menu | OK | |
| Press Enter without a name | Nothing happens | OK | |

## Menus and cheats

| Test | Expected result | Script | By hand |
|---|---|---|---|
| Open instructions and highscores | They open, and the button goes back to the menu | OK | |
| Pause, wait, then continue | The time and the player did not move, blue ghosts are still blue | OK | |
| Pause, then Main Menu | Back to the menu without a name | OK | |
| Use each of the 6 cheats | The effect is visible, the button is green when on | OK | |
| Skip all 10 levels | Victory screen | OK | |
| Put bad entries in the highscore file | They are skipped, the game continues | OK | |

## Packaged game

| Test | Expected result | Script | By hand |
|---|---|---|---|
| `make package`, then open the program | The game starts without an argument | OK (Linux) | |
| Change `config.json` next to the program | The new settings are used | OK (Linux) | |
| Save a score, close, open again | The score is still there | | |

## Full run

A bot with the invincibility cheat finished all 10 levels in 10 games out of 10 with the default config (278 pacgums, 120 seconds). It had at least 34 seconds left after each of the first 9 levels.

The full game also ran on Python 3.10.