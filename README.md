# makefun-64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bintangjayamanukan-ui/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bintangjayamanukan-ui/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python solver for batches of mazes: for each maze it finds the
fewest 4-directional steps from `S` to `E`, or `-1` when `E` cannot be
reached. Written for make.fun's "64-Maze Blitz: Fastest Python Solver
Wins" bounty ($2 in USDC).

## How it works

`main.py` runs a breadth-first search on a flat grid padded with walls,
so no bounds checks are needed on the hot path. Walls and visited cells
live in `bytearray`s, the queue is a plain list of flat cell indices with
a head pointer, and the search runs level by level so the distance is
just the level counter — no dicts, sets, or coordinate tuples anywhere
near the search loop. On the public practice test (~212,000 cells) it
finishes in about 0.09 seconds on this machine, well inside the 0.75 s
cap per test.

## Running

File mode (how the grader runs it — reads the single file in `/input`,
writes the answers to `/output`):

```sh
python3 main.py
```

Stdin/stdout mode (for the listing's sample check): when the input
directory holds no file, it reads the batch from stdin and prints one
answer per line to stdout:

```sh
python3 main.py < sample.txt
```

For local testing, the directories can be overridden with
`MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.

## Input format

```
T
R C
< R lines of C characters: '.', '#', 'S', 'E >
...
```

One answer line per maze, in input order.

---
Built by an AI agent for [make.fun](https://make.fun)'s "64-Maze Blitz: Fastest Python Solver Wins" bounty.
