#!/usr/bin/env python3
""" 2026/12: Unfathomable Workshop """

import networkx as nx
import re
import sys

DIRS = [
    (-1,  0),
    ( 1,  0),
    ( 0, -1),
    ( 0,  1),
]

room = lambda s: {
    (r, c): ch
        for r, ln in enumerate(s.split("\n"))
        for c, ch in enumerate(ln)
}
rooms = {
    name: (room(recursive), room(mundane))
        for name, recursive, mundane in
            re.findall(r'Room "(.)":\n\n(.*?)\n\n(.*?)(?:\n\n|$)', sys.stdin.read().strip(), re.DOTALL)
}

# Every room should have the same size, regardless of mode.
N       = max(rooms["T"][0])[0] + 1
doorway = lambda dr, dc: (N // 2 * (1 + dr), N // 2 * (1 + dc))

def distances(G, doors):
    G.add_nodes_from(doors.values())
    return {
        (d1, d2): dist[v]
            for d1, u in doors.items()
            for dist in [
                nx.single_source_dijkstra_path_length(G, u),
            ]
            for d2, v in doors.items()
            if d1 != d2 and v in dist
    }

# Find the distances between the doorways of the mundane rooms.
dists = {}
for name, (_, mundane) in rooms.items():
    G = nx.grid_2d_graph(N, N)
    G.remove_nodes_from(p for p, ch in mundane.items() if ch == "#")
    dists[name] = distances(G, { d: doorway(*d) for d in DIRS })

# In general, it is difficult (impossible?) to solve a recursive room without fully expanding the
# grid. However, Eric has been kind: the input is designed such that the recursive rooms, like the
# mundane rooms, have only one functional entrance on the middle of each side. This ensures that the
# naive recursion works.
for _ in range(1 + 8):
    dists0 = {}
    for name, (recursive, _) in rooms.items():
        G = nx.Graph()
        for (r, c), ch in recursive.items():
            G.add_weighted_edges_from(
                ((r, c, d1), (r, c, d2), dist)
                    for (d1, d2), dist in dists[ch].items()
            )
            for dr, dc in DIRS:
                if (r + dr, c + dc) in recursive:
                    G.add_edge((r, c, (dr, dc)), (r + dr, c + dc, (-dr, -dc)), weight=1)
                else:
                    assert (r, c) == doorway(dr, dc) or all(d1 != (dr, dc) for d1, _ in dists[ch]), \
                        "This room can be entered from an unexpected place!"
        dists0[name] = distances(G, { d: (*doorway(*d), d) for d in DIRS })
    dists = dists0

print("Part 1:", dists["T"][(0, -1), (0, 1)])
print("Part 2:", "Deliver the Supplies")
