#!/usr/bin/env python3
"""Fastest-possible BFS maze solver for the make.fun 64-Maze Blitz bounty.

Reads a batch of mazes and writes the shortest 4-directional path length
from 'S' to 'E' per maze (or -1 when unreachable).

Modes:
  * File mode (grading): reads the single file in /input (or
    $MAKEFUN_INPUT_DIR) and writes the answers to /output/<id>.out
    (or $MAKEFUN_OUTPUT_DIR).
  * Stdin/stdout fallback: when the input directory holds no file,
    reads the batch from stdin and prints the answers to stdout.

Speed: a flat grid padded with walls, a bytearray for walls/visited, and a
plain list of ints used as a queue with a head pointer. No dicts, sets or
coordinate tuples on the hot path; BFS runs level by level so the distance
is just the level counter.
"""

import os
import sys

HASH = 35   # '#'
START = 83  # 'S'
EXIT = 69   # 'E'


def solve_one(lines, pos, rows, cols):
    """Solve one maze; lines[pos] is its first row. Returns (answer, next_pos)."""
    width = cols + 2
    wall = bytearray((rows + 2) * width)
    # Border rows/columns stay walls (bytearray starts as 0, so set them).
    wall[0:width] = b"\x01" * width
    wall[-width:] = b"\x01" * width
    for r in range(1, rows + 1):
        base = r * width
        wall[base] = 1
        wall[base + width - 1] = 1
    start = -1
    goal = -1
    for r in range(rows):
        row = lines[pos + r]
        base = (r + 1) * width + 1
        for j, ch in enumerate(row):
            if ch == HASH:
                wall[base + j] = 1
            elif ch == START:
                start = base + j
            elif ch == EXIT:
                goal = base + j
    # BFS, level by level. `seen` doubles as the visited set.
    seen = bytearray(len(wall))
    seen[start] = 1
    queue = [start]
    append = queue.append
    head = 0
    dist = 0
    while head < len(queue):
        end = len(queue)
        dist += 1
        while head < end:
            cell = queue[head]
            head += 1
            if cell == goal:
                return dist - 1, pos + rows
            # Four neighbours; the padded border is always a wall, so no
            # bounds checks are needed.
            n = cell - 1
            if not wall[n] and not seen[n]:
                seen[n] = 1
                append(n)
            n = cell + 1
            if not wall[n] and not seen[n]:
                seen[n] = 1
                append(n)
            n = cell - width
            if not wall[n] and not seen[n]:
                seen[n] = 1
                append(n)
            n = cell + width
            if not wall[n] and not seen[n]:
                seen[n] = 1
                append(n)
    return -1, pos + rows


def solve_all(data):
    lines = data.split(b"\n")
    total = int(lines[0])
    pos = 1
    out = []
    for _ in range(total):
        dims = lines[pos].split()
        rows = int(dims[0])
        cols = int(dims[1])
        pos += 1
        answer, pos = solve_one(lines, pos, rows, cols)
        out.append(str(answer).encode())
    return b"\n".join(out) + b"\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve_all(data)
        out_name = name[:-3] + ".out"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, out_name), "wb") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve_all(data))


if __name__ == "__main__":
    main()
