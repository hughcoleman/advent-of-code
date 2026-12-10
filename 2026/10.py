#!/usr/bin/env python3
""" 2026/10: Icy Expanse """

import collections as cl
import heapq as hq
import math
import sys

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# We will assume that the input is compartmentalized; that is, the robots cannot interact.
def solve(maze):
    # Compute the distance from every point to its compartment's shelter.
    dist = {}
    for p, ch in maze.items():
        if ch == "S":
            assert p not in dist, "The region is not compartmentalized."
            dist[p], queue = 0, cl.deque([ p ])
            while queue:
                r, c = queue.popleft()
                for dr, dc in DIRS:
                    if (q := (r + dr, c + dc)) in maze and q not in dist:
                        dist[q] = dist[r, c] + 1
                        queue.append(q)

    robots = tuple(p for p, ch in maze.items() if ch == "@")
    yield sum(dist[p] for p in robots)

    # For Part 2, we'll use A*, with heuristic given by the farthest distance from robot to shelter.
    best = {
        robots: 0,
    }
    heap = [
        (max(dist[p] for p in robots), 0, robots)
    ]
    while heap:
        bound, n, robots = hq.heappop(heap)
        if bound == -n:
            yield -n
            return

        for dr, dc in DIRS:
            robots0 = tuple(
                (r + dr, c + dc) if (r + dr, c + dc) in maze else (r, c)
                    for r, c in robots
            )
            if -n + 1 < best.get(robots0, math.inf):
                best[robots0] = -n + 1
                hq.heappush(heap, (-n + 1 + max(dist[p] for p in robots0), -(-n + 1), robots0))

mazes = [
    {
        (r, c): ch for r, ln in enumerate(maze.split("\n"))
                   for c, ch in enumerate(ln)
                   if ch != "#"
    }
        for maze in sys.stdin.read().strip().split("\n\n")
]
maze_solutions = [
    tuple(solve(maze)) for maze in mazes
]
print("Part 1:", math.prod(part1 for part1, _ in maze_solutions))
print("Part 2:", math.prod(part2 for _, part2 in maze_solutions))
