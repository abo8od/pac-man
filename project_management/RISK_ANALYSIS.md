# Risk Analysis

## Open risks

| Risk | Why it matters | What we do |
|---|---|---|
| Some game mechanics may be difficult to explain during the defense | The reviewer may ask about implementation details or request a small change | Review every file and practice explaining the main algorithms and game mechanics |
| A drawing function has no MLX equivalent | The subject only allows functions that exist in a similar form in MLX | All drawing is in `ui/`. Images are already at their final size, so nothing is resized. Custom fonts and rounded buttons may still be questioned |
| The maze package changes or is missing | It is reinstalled during the review | Only `maze/builder.py` uses it, and an error gives a clear message |
| No automatic tests in the repository | A change can break something without a warning | Follow [TEST_PLAN.md](TEST_PLAN.md) after each change |
| The packaged game was only tested on Linux | It may behave differently on Windows | Build it on each system and test it before the upload |

## Technical risks and how the code handles them

| Risk | Solution |
|---|---|
| Ghosts stop moving because shared frame counters get out of step | Each ghost has its own counter |
| Collisions do not match the picture | They use the exact position between two cells |
| Skipping the last level crashes | The game checks if there is a next level |
| A new run starts with the lives and score of the last one | A new `Session` is created for each run |
| Later mazes repeat, because the package resets Python's `random` | Seeds come from a separate random source |
| A broken highscore file closes the game | Bad entries are skipped |
| A missing image gives a traceback | `AssetError` with a clear message |
| `lives: 0` or `true` in the config | Every value has limits, and `true` is not a number |
| Finishing a level on a corner pacgum costs a life | The new level starts before ghosts are checked |
| Turning off the speed cheat makes the player jump | The speed only changes between two moves |

## Bugs fixed in phase 8

| Bug | Solution | Commit |
|---|---|---|
| Two ghosts touching the player took 2 lives | Only one life can be lost at a time | `bda0fd2` |
| A ghost near the middle took all the lives in a few frames | All the ghosts go back to their corners after a lost life | `91db98f` |
| Ghost timers kept running during the pause | They count game frames instead of real time | `e1aec4d` |
| Random ghosts could turn straight back | They only go back if there is no other way | `8c5c7ba` |
| A ghost repeated its last step when it stopped being blue | It always moves after a change of state | `70fda66` |