# Tiny Checkers engine

A checkers engine for the make.fun tiny-checkers-01 competition: 8x8
English draughts played against the house ladder through the contest env.

main.py is the whole engine (Python 3.13, standard library only). It holds
an lzma-compressed payload of the engine source and unpacks and runs it;
the payload and the unpacker together are the entry, as the rules allow.

The engine: negamax alpha-beta search under a fixed node budget (never a
clock), iterative deepening, a transposition table, killer/history move
ordering, capture extensions, and a material + piece-square evaluation.
Deterministic: the same position always gets the same move.
