#!/usr/bin/env python3
""" 2026/06: Obscured Airfield """

import itertools as it
import math
import networkx as nx
import sys

G = nx.parse_adjlist(
    sys.stdin.read().replace("-", " ").replace(",", " ").splitlines(),
    nodetype=int
)

N = math.isqrt(len(G))
assert N*N == len(G), "Expected a square number of vertices in the graph."
assert N % 2 == 1, "Expected a square with odd side length."

corners = [
    v for v, degree in G.degree if degree == 2
]
assert len(corners) == 4, "Expected four corners."

corner_dist = {
    c: nx.single_source_shortest_path_length(G, c) for c in corners
}

# The centre light is the one that is a distance of N - 1 from every corner.
print("Part 1:", next(v for v in G if all(corner_dist[c][v] == N - 1 for c in corners)))

# Each choice of corner `a` at zero with an **adjacent** corner `b` at (N - 1)i specifies one of the
# eight possible symmetries of the grid.
anchors = {
    1: 47 + 30j,
    2: 29 + 59j,
    3: 56 + 35j,
}
for a, b in it.product(corners, repeat=2):
    if corner_dist[a][b] > N - 1:
        continue

    # The light at x + yi is a distance x + y from `a` and a distance x + (N - 1 - y) from `b`, so
    # we can position each light.
    pos = {
        v: complex((corner_dist[a][v] + corner_dist[b][v] - N + 1) // 2, (corner_dist[a][v] - corner_dist[b][v] + N - 1) // 2)
            for v in G
    }

    # Is each anchor offset by a consistent amount?
    offset = anchors[1] - pos[1]
    if all(pos[v] + offset == z for v, z in anchors.items()):
        break
else:
    assert False, "Failed to position the lights."

z = pos[2026] + offset
print("Part 2:", f"{z.real:.0f},{z.imag:.0f}")
