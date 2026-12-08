# Tiny Checkers Engine

A checkers engine in under 4 KB of Python for make.fun's Tiny Checkers bounty: alpha-beta search with quiescence, a transposition table and iterative deepening, fully deterministic (fixed node budget, no clock).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yutostore-ind/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yutostore-ind/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## Run

The engine talks to the trial env at `MAKEFUN_ENV_URL`: `POST /game {}` serves the game in play, `POST /move {"game": n, "move": "c3d4"}` plays a move, and the loop ends when the env answers `"done"`.

## License

MIT — see LICENSE.
