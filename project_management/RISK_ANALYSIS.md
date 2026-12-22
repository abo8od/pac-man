# Risk Analysis

## Open risks

| Risk | Why it matters | What we do |
|---|---|---|
| We cannot explain some code at the defense | AI wrote a large part of the refactored code, and the reviewer may ask for a small change | Read every file, and practice small changes such as a new cheat or another ghost speed |
| A drawing function has no MLX equivalent | The subject only allows functions that exist in a similar form in MLX | All drawing is in `ui/`. Images are already at their final size, so nothing is resized. Custom fonts and rounded buttons may still be questioned |
| The maze package changes or is missing | It is reinstalled during the review | Only `maze/builder.py` uses it, and an error gives a clear message |
| No automatic tests in the repository | A change can break something without a warning | Follow [TEST_PLAN.md](TEST_PLAN.md) after each change |
| The packaged game was only tested on Linux | It may behave differently on Windows | Build it on each system and test it before the upload |

## Known bugs, kept for phase 8

| Bug | Effect |
|---|---|
| Two ghosts touch the player in the same frame | 2 lives are lost instead of 1 |
| Ghost timers keep running during the pause | Blue ghosts can turn back to normal while the game is paused |
| Random ghosts can turn straight back | They look undecided |
| A ghost repeats its last step when it stops being blue | It jumps back by one cell |

## Risks that happened

### In the first version

| Problem | Solution |
|---|---|
| Ghosts stopped moving after a restart, because two frame counters had to stay in step | Each counter is checked alone. Now each ghost has its own |
| Collisions did not match the picture | They use the exact position between two cells |
| Skipping the last level crashed | The game checks if there is a next level |
| A new run started with the old lives and score | Everything is rebuilt. Now a new `Session` is created |
| The flake8 line limit had been raised to 100 | The default limit of 79 is used |

### During the refactoring

| Problem | Solution |
|---|---|
| Later mazes could repeat, because the package resets Python's `random` | Seeds come from a separate random source |
| A broken highscore file closed the game | Bad entries are skipped |
| A missing image gave a traceback | `AssetError` with a clear message |
| `lives: 0` or `true` was accepted in the config | Every value has limits, and `true` is not a number |
| Finishing a level on a corner pacgum could cost a life | The new level starts before ghosts are checked |
| Turning off the speed cheat made the player jump | The speed only changes between two moves |
