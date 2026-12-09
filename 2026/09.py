#!/usr/bin/env python3
""" 2026/09: Peaceful Parlor """

import sys

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
TRACE_SHAPES = {
    "|": {U, D},
    "-": {L, R},
    "F": {D, R},
    "7": {D, L},
    "L": {U, R},
    "J": {U, L},
    ".": {U, D, L, R}, # a damaged trace could connect in any direction
}
TRACE_COSTS = {
    "|":  2,
    "-":  3,
    "F":  5,
    "7":  7,
    "L": 11,
    "J": 13,
}
TRACE_SHAPE_COSTS = {
    frozenset(TRACE_SHAPES[ch]): cost
        for ch, cost in TRACE_COSTS.items()
}

board = {
    (r, c): ch
        for r, ln in enumerate(sys.stdin.read().strip().split("\n"))
        for c, ch in enumerate(ln)
        if ch != "#"
}

# Essentially, we are searching for a Hamiltonian cycle in the graph whose edges join tiles which
# could connect to each other in the input. (For efficiency, we'll also separately store the number
# of edges and the endpoints of partial paths.)
edge = lambda p, q: (min(p, q), max(p, q))
edges = {
    edge((r, c), q): False
        for (r, c), ch in board.items()
        for dr, dc in TRACE_SHAPES[ch]
        if (q := (r + dr, c + dc)) in board and (-dr, -dc) in TRACE_SHAPES[board[q]]
}
edges_n = 0
paths = {}

def neighbours(p):
    r, c = p
    return {
        (dr, dc): q for dr, dc in [U, D, L, R] if edge(p, (q := (r + dr, c + dc))) in edges
    }

queue = set(board)
part2 = False

def pick(p, q):
    global edges_n
    if edges[edge(p, q)]:
        return
    edges[edge(p, q)] = True
    edges_n = edges_n + 1

    # Picking pq joins the path ending at p with the path ending at q. In Part 2, this must not
    # close a loop prematurely.
    p0, q0 = paths.pop(p, p), paths.pop(q, q)
    if p0 == q:
        assert (not part2) or edges_n == len(board), "A loop was closed prematurely."
    else:
        paths[p0], paths[q0] = q0, p0

    # Recheck p and q (which have a new edge), and p0 and q0 (which are the ends of a new path).
    queue.update((p, q, p0, q0))

def discard(p, q):
    del edges[edge(p, q)]
    queue.update((p, q))

def propagate():
    while queue:
        p = queue.pop()

        # Every vertex has degree two. So if only two edges incident to p remain, both are used; and
        # if two are are used, the rest can be discarded.
        qs   = list(neighbours(p).values())
        used = [
            q for q in qs if edges[edge(p, q)]
        ]
        assert len(used) <= 2 <= len(qs), "Too many or not enough edges."
        if len(qs) == 2:
            for q in qs:
                pick(p, q)
        elif len(used) == 2:
            for q in set(qs) - set(used):
                discard(p, q)

        # In Part 2, the two ends of a path can't be joined (unless that would complete the cycle).
        if part2:
            if p in paths and edges.get(edge(p, paths[p])) is False and edges_n + 1 != len(board):
                discard(p, paths[p])

def cost():
    return sum(
        (1 + r + 1000*c) * TRACE_SHAPE_COSTS.get(frozenset(neighbours((r, c))), 0)
            for (r, c) in board
    )

propagate()
print("Part 1:", cost())

part2 = True
queue.update(paths) # Re-queue path ends, which are the only cells that need to be rechecked.
propagate()
assert all(edges.values()), "The naive algorithm failed!"

print("Part 2:", cost())
