# Tiny Checkers Engine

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
