# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

**Tiny Checkers 4K.** The strongest checkers engine in 4 KB of Python — a bitboard
engine (alpha-beta + transposition table + quiescence) that plays 8x8 English
draughts against the house Elo ladder. One file, 4,094 bytes, Python 3.13 standard
library only, fully deterministic, no model calls.

## Run it

Grade locally with the kit (no Docker — `--driver process`):

```
node <kit>/cli/makefun.mjs grade-local --kit <kit> --repo .
```

The engine speaks the kit's env protocol over `MAKEFUN_ENV_URL`: it reads the
position and replies with its move.
