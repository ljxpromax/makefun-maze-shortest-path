#!/usr/bin/env python3
"""Fastest Python 3.13 Maze Shortest-Path Solver.

Reads the single input file in MAKEFUN_INPUT_DIR (fallback /input),
writes one answer per maze to the matching file in MAKEFUN_OUTPUT_DIR
(fallback /output). Mazes are separated by one empty line; each answer
is the fewest 4-directional moves from S to E, or -1 if unreachable.

Search: bidirectional breadth-first search, expanding the smaller
frontier one level at a time, over a byte grid padded with a wall
border so neighbour checks need no bounds tests. The best meeting
edge of the level where the two searches first touch is the answer.
"""
import os


def solve(rows):
    c = len(rows[0])
    w = c + 2
    wall = b"#" * w
    grid = bytearray(wall)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += wall
    start = grid.find(83)  # 'S'
    end = grid.find(69)    # 'E'
    if start == -1 or end == -1:
        return -1
    # Signed distances: +(d+1) from S, -(d+1) from E, 0 unvisited.
    # Keeping the exact distance of the cell where the two searches
    # meet makes the first meeting edge provably a shortest path.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[end] = -1
    front_a = [start]
    front_b = [end]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        # Expand the smaller frontier one level.
        if len(front_a) <= len(front_b):
            dist_a += 1
            mark = dist_a + 1
            nxt = []
            append = nxt.append
            best = None
            for u in front_a:
                for v in (u - w, u + w, u - 1, u + 1):
                    s = dist[v]
                    if s == 0:
                        if grid[v] != 35:  # '#'
                            dist[v] = mark
                            append(v)
                    elif s < 0:
                        cand = dist_a - s - 1
                        if best is None or cand < best:
                            best = cand
            if best is not None:
                return best
            front_a = nxt
        else:
            dist_b += 1
            mark = -dist_b - 1
            nxt = []
            append = nxt.append
            best = None
            for u in front_b:
                for v in (u - w, u + w, u - 1, u + 1):
                    s = dist[v]
                    if s == 0:
                        if grid[v] != 35:
                            dist[v] = mark
                            append(v)
                    elif s > 0:
                        cand = dist_b + s - 1
                        if best is None or cand < best:
                            best = cand
            if best is not None:
                return best
            front_b = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        rows = [r.rstrip(b"\r") for r in block.split(b"\n") if r]
        if rows:
            answers.append(str(solve(rows)))
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
