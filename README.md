# Tiny Checkers — a checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nauquu/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nauquu/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (4,029 bytes, readable source, Python 3.13 standard library only) is a
complete 8x8 English draughts engine: forced-capture move generation with maximal
jump sequences, negamax alpha-beta search with a transposition table, killer and
history move ordering, capture extensions, and iterative deepening under a fixed
14,000-node budget, so play is deterministic and never reads the clock. It speaks
the competition environment protocol: it requests games from `MAKEFUN_ENV_URL`
and answers with square-sequence moves.

Run it with the environment URL set:

    MAKEFUN_ENV_URL=<env-url> python3.13 main.py
