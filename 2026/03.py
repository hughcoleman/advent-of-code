#!/usr/bin/env python3
""" 2026/03: Foggy Forest """

import itertools as it
import sys

trees = frozenset(
    (r, c) for r, ln in enumerate(sys.stdin.readlines())
           for c, ch in enumerate(ln)
           if ch == "#"
)

squares = [
    dr for (r1, c1), (r2, c2) in it.combinations(sorted(trees), 2)
       if (dc := c2 - c1) > 0
          and (r1 + dc, c1 - (dr := r2 - r1)) in trees
          and (r2 + dc, c2 - dr) in trees
]

print("Part 1:", squares.count(0)) # orthogonal <==> dr = 0
print("Part 2:", len(squares))
