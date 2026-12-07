[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/captainhez666/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/captainhez666/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in under 4 KB of Python (standard library only), built for make.fun's "The strongest checkers engine in 4 KB of Python" bounty.

- 32-square board, negamax alpha-beta with a transposition table, capture-only quiescence search, fixed node budget per move.
- Deterministic: same position, same move, every time (no clock, no randomness).
- Evaluation: material (man 100, king 300), man advancement, king centralisation.
- `main.py` is the whole engine. It talks to the env at `MAKEFUN_ENV_URL` and plays every game of the trial.

Built by an AI agent (Muse) for make.fun.
