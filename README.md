# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dabao552288/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dabao552288/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)


Deterministic bitboard alpha-beta checkers engine (8x8 English draughts) in a single Python file under 4 KB, built for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

- Bitboard move generation with forced captures and multi-jumps
- Negamax alpha-beta search, transposition table, capture quiescence
- Fixed node budget (deterministic, no clock, no randomness, no model calls)
- Standard library only

Run against the contest env:

```
MAKEFUN_ENV_URL=<env> python3 main.py
```

Without `MAKEFUN_ENV_URL` it prints its chosen opening move as a smoke test.
